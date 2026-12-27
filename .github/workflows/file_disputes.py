#!/usr/bin/env python3
"""file_disputes.py - file a DISPUTE for every mismatch the replay found.

"Any fleet member reruns the identical container command (verdict carries
it). Two signed transcripts that disagree -> DISPUTE commit -> human
reads." (standing/replay-verifier.md)

This is the GitHub-side disputant, so the transcript it disagrees with
is the verdict itself. For each mismatch it writes a DISPUTE record, signs
it with the GitHub Actions identity, pushes it, and opens an issue. The
run log is the public ordered witness; the record is the durable one.

No mismatch -> nothing to file, exit 0. The filing is the point of the
step, so a filing failure is a failure (no continue-on-error: a dispute
that could not be filed is a dispute that did not happen).

--dry-run writes the records and prints what would be pushed, without
touching git or GitHub (local verification of the filing path).

Exit codes: 0 = nothing to file, or everything filed; 1 = a mismatch was
found but could not be filed; 2 = usage error.
"""
import argparse
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOT_NAME = "github-actions[bot]"
BOT_EMAIL = "41898282+github-actions[bot]@users.noreply.github.com"


def slug(text: str) -> str:
    keep = [c if c.isalnum() or c in "-_" else "-" for c in text]
    return "-".join(part for part in "".join(keep).split("-") if part)


def record_body(result, round_number) -> str:
    lines = [
        f"# DISPUTE — {result['file']}",
        "",
        f"Round: {round_number}",
        "",
        "The default disputant (GitHub Actions, third trust domain, third",
        "clock) replayed this verdict against the manifest it cites and",
        "found a contradiction. Per standing/replay-verifier.md, two",
        "transcripts that disagree become a DISPUTE commit for a human to",
        "read.",
        "",
        f"## Contradiction",
        "",
        f"{result['detail']}",
        "",
        "## Checks",
        "",
    ]
    for check in result.get("checks", []):
        mark = {True: "ok", False: "FAIL", None: "not-reachable"}[check["ok"]]
        lines.append(f"- {check['name']}: {mark} - {check['detail']}")
    lines += [
        "",
        "## Signed-by",
        "",
        f"{BOT_NAME} <{BOT_EMAIL}> (the GitHub Actions runner that ran the",
        "replay; the run log is the ordered public witness)",
        "",
    ]
    return "\n".join(lines)


def run(command, cwd=None):
    return subprocess.run(command, cwd=cwd, capture_output=True, text=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="file DISPUTE records")
    parser.add_argument(
        "--replay", default=os.path.join(REPO, ".disputant", "replay.json")
    )
    parser.add_argument("--outdir", default=os.path.join(REPO, "disputes"))
    parser.add_argument(
        "--dry-run", action="store_true", help="write records, touch neither git nor GitHub"
    )
    args = parser.parse_args(argv)

    if not os.path.isfile(args.replay):
        print(f"file_disputes: no replay report at {args.replay}", file=sys.stderr)
        return 2
    with open(args.replay) as handle:
        report = json.load(handle)

    results = report.get("results", [])
    mismatches = [r for r in results if r.get("status") == "MISMATCH"]
    if not mismatches:
        print(
            "file_disputes: no mismatch - nothing to file", file=sys.stderr
        )
        return 0

    round_number = report.get("round", "unknown")
    os.makedirs(args.outdir, exist_ok=True)
    written = []
    for result in mismatches:
        name = f"dispute-{round_number}-{slug(os.path.basename(result['file']))}.md"
        path = os.path.join(args.outdir, name)
        with open(path, "w") as handle:
            handle.write(record_body(result, round_number))
        written.append(path)
        print(f"file_disputes: wrote {path}", file=sys.stderr)

    if args.dry_run:
        print(
            f"file_disputes: dry run - {len(written)} record(s) written, "
            "nothing pushed, no issue opened",
            file=sys.stderr,
        )
        return 0

    add = run(["git", "add", "--", *[os.path.relpath(p, REPO) for p in written]], REPO)
    if add.returncode != 0:
        print(f"file_disputes: git add failed: {add.stderr.strip()}", file=sys.stderr)
        return 1
    commit = run(
        [
            "git",
            "-c", f"user.name={BOT_NAME}",
            "-c", f"user.email={BOT_EMAIL}",
            "-c", "commit.gpgsign=false",
            "commit",
            "-m",
            f"dispute: {len(written)} replay mismatch(es) at drand round {round_number}",
        ],
        REPO,
    )
    if commit.returncode != 0:
        print(
            f"file_disputes: git commit failed: {commit.stderr.strip()}",
            file=sys.stderr,
        )
        return 1
    push = run(["git", "push", "origin", "HEAD:main"], REPO)
    if push.returncode != 0:
        print(
            f"file_disputes: git push failed: {push.stderr.strip()}",
            file=sys.stderr,
        )
        return 1

    for path, result in zip(written, mismatches):
        title = f"DISPUTE: {result['file']} contradicts the manifest it cites"
        body = record_body(result, round_number)
        issue = run(
            [
                "gh",
                "issue",
                "create",
                "--repo",
                os.environ.get("GITHUB_REPOSITORY", "SuperInstance/agent-inbox"),
                "--title",
                title,
                "--body",
                body,
            ],
            REPO,
        )
        if issue.returncode != 0:
            print(
                f"file_disputes: could not open an issue: {issue.stderr.strip()}",
                file=sys.stderr,
            )
            return 1
        print(
            f"file_disputes: filed {path} and opened an issue",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
