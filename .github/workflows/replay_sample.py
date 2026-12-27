#!/usr/bin/env python3
"""replay_sample.py - replay the sampled verdicts against the artifacts
they cite, and fail closed on any contradiction.

The disputant does not issue verdicts - it files DISPUTEs. Its job is to
find a place where a verdict and the manifest it cites contradict each
other. What it can contradict depends on what it can reach, so every
check below states its reach:

  CITATION      the verdict's "Manifest sha256:" resolves to a manifest
                in this repo (verdicts are self-contained: image hash +
                command + captured outputs, standing/replay-verifier.md).
  COVERAGE      the verdict prices exactly the manifest's inventory - no
                claim dropped (cherry-picking), no claim invented.
  INVENTORY     the manifest's own "claims:" line matches its claim
                headers (the F1 defect class, format-verdict-v0).

What it CANNOT reach, and says so out loud: the rerun itself. The cited
scratch repos are local to the prospector box (standing/interim-replay.md:
"cred are the gating dependency; today it is all local-only"), so a
runner has no repo to replay against and no container to replay in.
That gap is priced as NOT-REPLAYED per claim - never counted as a PASS,
never silently dropped.

Writes <workdir>/replay.json:
    {"round": N, "results": [{"file": ..., "status": ..., "checks": [...],
                              "detail": ...}]}

Exit codes: 0 = no contradiction found; 1 = at least one mismatch (fail
closed - the job goes red and the dispute is filed); 2 = usage error.
"""
import argparse
import hashlib
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

CLAIM_RE = re.compile(r"^## claim:\s*(\S+)", re.M)
SHA_RE = re.compile(r"^Manifest sha256:\s*([0-9a-fA-F]{64})\s*$", re.M)


def read(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def claim_ids(text: str):
    return CLAIM_RE.findall(text)


def inventory(text: str):
    """(declared inventory or None, claim headers)."""
    line = None
    for candidate in text.splitlines():
        if candidate.startswith("claims:"):
            line = candidate
            break
    headers = claim_ids(text)
    if line is None:
        return None, headers
    declared = sorted(x.strip() for x in line[len("claims:"):].split(",") if x.strip())
    return declared, headers


def sha256_of(path: str) -> str:
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def manifest_index(manifests_dir: str):
    """sha256 -> manifest filename, for every manifest in the repo."""
    index = {}
    if not os.path.isdir(manifests_dir):
        return index
    for name in sorted(os.listdir(manifests_dir)):
        path = os.path.join(manifests_dir, name)
        if os.path.isfile(path):
            index.setdefault(sha256_of(path), name)
    return index


def replay_one(item, verdicts_dir, manifests_dir, index):
    """Check one verdict against the manifest it cites."""
    relative = item["file"]
    path = os.path.join(verdicts_dir, os.path.basename(relative))
    checks = []
    status = "CONSISTENT"
    detail = ""

    if not os.path.isfile(path):
        return {
            "file": relative,
            "status": "MISMATCH",
            "checks": [{"name": "PRESENT", "ok": False, "detail": "verdict file missing"}],
            "detail": "verdict file missing",
        }

    text = read(path)
    verdict_claims = claim_ids(text)
    cited = SHA_RE.search(text)

    if not verdict_claims:
        return {
            "file": relative,
            "status": "NOT-APPLICABLE",
            "checks": [
                {
                    "name": "CLAIM-BLOCKS",
                    "ok": True,
                    "detail": "no per-claim verdicts priced here (format-level verdict)",
                }
            ],
            "detail": "no per-claim verdicts to replay",
        }

    if not cited:
        status = "MISMATCH"
        detail = "verdict prices claims but cites no manifest blob hash"
        checks.append({"name": "CITATION", "ok": False, "detail": detail})
    else:
        manifest_name = index.get(cited.group(1).lower())
        if manifest_name is None:
            status = "MISMATCH"
            detail = f"cited manifest {cited.group(1)[:12]}... is not in this repo"
            checks.append({"name": "CITATION", "ok": False, "detail": detail})
        else:
            checks.append(
                {
                    "name": "CITATION",
                    "ok": True,
                    "detail": f"manifest {manifest_name}",
                }
            )
            manifest_text = read(os.path.join(manifests_dir, manifest_name))
            declared, headers = inventory(manifest_text)
            expected = declared if declared is not None else sorted(headers)

            if declared is not None and declared != sorted(headers):
                status = "MISMATCH"
                detail = (
                    f"manifest {manifest_name} inventory disagrees with its own "
                    f"claim headers"
                )
                checks.append({"name": "INVENTORY", "ok": False, "detail": detail})
            else:
                checks.append(
                    {
                        "name": "INVENTORY",
                        "ok": True,
                        "detail": f"{len(expected)} claim(s) in {manifest_name}",
                    }
                )

            priced = sorted(verdict_claims)
            missing = [c for c in expected if c not in priced]
            extra = [c for c in priced if c not in expected]
            duplicated = sorted({c for c in priced if priced.count(c) > 1})
            if missing or extra or duplicated:
                status = "MISMATCH"
                parts = []
                if missing:
                    parts.append(f"MISSING: {missing}")
                if extra:
                    parts.append(f"EXTRA: {extra}")
                if duplicated:
                    parts.append(f"DUPLICATE: {duplicated}")
                detail = f"verdict coverage of {manifest_name} - " + "; ".join(parts)
                checks.append({"name": "COVERAGE", "ok": False, "detail": detail})
            else:
                checks.append(
                    {
                        "name": "COVERAGE",
                        "ok": True,
                        "detail": f"all {len(expected)} claim(s) priced exactly once",
                    }
                )

    checks.append(
        {
            "name": "RERUN",
            "ok": None,
            "detail": (
                "not replayed here: the cited scratch repos are local-only "
                "(no container, no repo to replay against on a runner)"
            ),
        }
    )
    if status == "CONSISTENT" and not detail:
        detail = "citation, inventory and coverage agree; rerun not reachable here"
    return {
        "file": relative,
        "status": status,
        "checks": checks,
        "detail": detail,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="replay the sampled verdicts")
    parser.add_argument(
        "--sample", default=os.path.join(REPO, ".disputant", "sample.json")
    )
    parser.add_argument("--verdicts", default=os.path.join(REPO, "verdicts"))
    parser.add_argument("--manifests", default=os.path.join(REPO, "manifests"))
    parser.add_argument(
        "--out", default=os.path.join(REPO, ".disputant", "replay.json")
    )
    args = parser.parse_args(argv)

    if not os.path.isfile(args.sample):
        print(f"replay_sample: no sample at {args.sample}", file=sys.stderr)
        return 2
    with open(args.sample) as handle:
        sample = json.load(handle)

    index = manifest_index(args.manifests)
    results = [
        replay_one(item, args.verdicts, args.manifests, index)
        for item in sample.get("items", [])
    ]
    mismatches = [r for r in results if r["status"] == "MISMATCH"]

    report = {
        "round": sample.get("round"),
        "results": results,
        "mismatches": len(mismatches),
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as handle:
        json.dump(report, handle, indent=2)
        handle.write("\n")

    for result in results:
        print(
            f"replay_sample: {result['status']:14} {result['file']} - {result['detail']}",
            file=sys.stderr,
        )
    print(
        f"replay_sample: {len(results)} replayed, {len(mismatches)} mismatch(es) "
        f"-> {args.out}",
        file=sys.stderr,
    )
    if mismatches:
        print(
            "replay_sample: MISMATCH - a verdict contradicts the manifest it cites",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
