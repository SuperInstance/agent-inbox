#!/usr/bin/env python3
"""dr_round.py - fetch the epoch salt from drand (third-party clock).

The workflow line this replaces was:

    curl -sf https://api.drand.sh/chains/<hash>/public/latest \
      | tee drand.json \
      | python3 -c "import json,sys; print('drand_round='+str(json.load(sys.stdin)['round']))"

drand moved that public route to /v2/chains/{hash}/rounds/latest. The old
route now answers 404, and `curl -sf` throws away the body of an HTTP
error, so the JSON parser was handed an empty string and died with

    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

This script fetches the beacon, validates the payload, and names the
failure in plain words. A body that is not the beacon's JSON is an error
to report, not an exception to swallow.

stdout (one `key=value` line, for $GITHUB_ENV):
    drand_round=<round>

Exit codes: 0 = round fetched and validated; 1 = the beacon could not be
used (HTTP error, empty body, malformed JSON, missing/invalid round);
2 = usage error.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

CHAIN_HASH = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"
DEFAULT_URL = f"https://api.drand.sh/v2/chains/{CHAIN_HASH}/rounds/latest"
USER_AGENT = (
    "agent-inbox-replay-disputant/1.0 "
    "(+https://github.com/SuperInstance/agent-inbox)"
)


class BeaconError(Exception):
    """The beacon could not be turned into a round number."""


def summarize(body: bytes) -> str:
    """One-line rendering of a body that is not what we asked for."""
    text = body.decode("utf-8", "replace").strip()
    if not text:
        return "(empty body)"
    if len(text) > 200:
        return text[:200] + "..."
    return text


def fetch(url: str, timeout: float, retries: int) -> bytes:
    """GET the beacon. Transport faults are retried; an HTTP answer is not."""
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"}
    )
    last = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                status = response.status
                body = response.read()
        except urllib.error.HTTPError as exc:
            detail = summarize(exc.read() or b"")
            raise BeaconError(f"HTTP {exc.code} from {url}: {detail}") from None
        except (urllib.error.URLError, OSError) as exc:
            last = f"could not reach {url}: {getattr(exc, 'reason', exc)}"
            if attempt < retries:
                time.sleep(2 * (attempt + 1))
                continue
            raise BeaconError(last) from None
        if status != 200:
            raise BeaconError(f"HTTP {status} from {url}: {summarize(body)}")
        return body
    raise BeaconError(last or f"could not reach {url}")


def parse_round(body: bytes, source: str) -> int:
    """Turn a beacon body into a round number, or say why it is not one."""
    text = body.decode("utf-8", "replace")
    if not text.strip():
        raise BeaconError(f"{source}: empty body - the beacon returned no payload")
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise BeaconError(
            f"{source}: body is not JSON ({exc.msg} at line {exc.lineno} "
            f"column {exc.colno}): {summarize(body)}"
        ) from None
    if not isinstance(payload, dict):
        raise BeaconError(
            f"{source}: expected a JSON object, got {type(payload).__name__}"
        )
    if "round" not in payload:
        raise BeaconError(f"{source}: JSON object carries no 'round' field")
    round_number = payload["round"]
    if isinstance(round_number, bool) or not isinstance(round_number, int):
        raise BeaconError(
            f"{source}: 'round' is not an integer ({round_number!r})"
        )
    return round_number


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="fetch and validate the drand epoch salt"
    )
    parser.add_argument(
        "--url", default=DEFAULT_URL, help="beacon URL to read the round from"
    )
    parser.add_argument(
        "--out", help="write the raw response body to this file (the transcript)"
    )
    parser.add_argument(
        "--from-file",
        help="read the body from this file instead of the network (tests)",
    )
    parser.add_argument(
        "--status",
        type=int,
        help="treat the body as an HTTP answer with this status (tests)",
    )
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument(
        "--retries",
        type=int,
        default=3,
        help="transport-fault retries (an HTTP answer is never retried)",
    )
    args = parser.parse_args(argv)

    if args.from_file:
        if not os.path.isfile(args.from_file):
            print(f"dr_round: no such file: {args.from_file}", file=sys.stderr)
            return 2
        with open(args.from_file, "rb") as handle:
            body = handle.read()
        source = args.from_file
        if args.status is not None and args.status != 200:
            print(
                f"dr_round: HTTP {args.status} from {source}: {summarize(body)}",
                file=sys.stderr,
            )
            return 1
    else:
        source = args.url
        try:
            body = fetch(args.url, args.timeout, max(args.retries, 0))
        except BeaconError as exc:
            print(f"dr_round: {exc}", file=sys.stderr)
            return 1

    if args.out:
        with open(args.out, "wb") as handle:
            handle.write(body)

    try:
        round_number = parse_round(body, source)
    except BeaconError as exc:
        print(f"dr_round: {exc}", file=sys.stderr)
        return 1

    print(f"dr_round: beacon {source} round {round_number}", file=sys.stderr)
    print(f"drand_round={round_number}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
