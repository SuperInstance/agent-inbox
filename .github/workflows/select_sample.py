#!/usr/bin/env python3
"""select_sample.py - pick what the disputant replays, in drand-keyed order.

Fleet scale today is a handful of verdicts, so the sample is 100% of the
verdict set (standing/replay-verifier.md: "replay 100% at current fleet
scale"). What the drand round buys is the ORDER: a public third-party
clock nobody can grind, so the queue cannot be pre-arranged to leave a
defect sitting at the back where no run ever reaches it.

Order = sha256("<round>:<file>") ascending. Deterministic given the
round; ungrindable without it.

Writes <workdir>/sample.json:
    {"round": N,
     "policy": "replay 100% of verdicts, drand-keyed order",
     "items": [{"file": "verdicts/000-firstlight.md", "key": "<hex>"}]}

Exit codes: 0 = sample written; 1 = no drand round (the salt is the whole
point - a queue chosen by the disputant itself is not a public queue);
2 = usage error.
"""
import argparse
import hashlib
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VERDICTS = os.path.join(REPO, "verdicts")


def round_from(args) -> int:
    if args.round is not None:
        return args.round
    raw = os.environ.get("drand_round", "").strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError:
        return None


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="select the replay sample")
    parser.add_argument("--round", type=int, help="drand round (default: $drand_round)")
    parser.add_argument(
        "--verdicts", default=VERDICTS, help="directory holding the verdict files"
    )
    parser.add_argument(
        "--out", default=os.path.join(REPO, ".disputant", "sample.json"),
        help="where to write the sample",
    )
    args = parser.parse_args(argv)

    round_number = round_from(args)
    if round_number is None:
        print(
            "select_sample: no drand round - set drand_round or pass --round. "
            "A queue the disputant picks for itself is not a public queue.",
            file=sys.stderr,
        )
        return 1

    if not os.path.isdir(args.verdicts):
        print(f"select_sample: no verdicts directory: {args.verdicts}", file=sys.stderr)
        return 1

    names = sorted(n for n in os.listdir(args.verdicts) if n.endswith(".md"))
    items = []
    for name in names:
        key = hashlib.sha256(f"{round_number}:{name}".encode()).hexdigest()
        items.append({"file": f"verdicts/{name}", "key": key})
    items.sort(key=lambda item: item["key"])

    sample = {
        "round": round_number,
        "policy": "replay 100% of verdicts, drand-keyed order",
        "items": items,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as handle:
        json.dump(sample, handle, indent=2)
        handle.write("\n")

    print(
        f"select_sample: round {round_number}, {len(items)} verdict(s) queued "
        f"-> {args.out}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
