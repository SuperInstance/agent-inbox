#!/usr/bin/env bash
# Regression suite for the disputant's replay gate.
#
# The gate is fail-closed: a verdict that contradicts the manifest it cites
# must be reported as a MISMATCH and must exit non-zero, so the CI job goes
# red and the dispute is filed. A verdict that agrees must exit zero.
#
# Each case is a directory with a manifests/ and a verdicts/ fixture. The
# placeholder @MANIFEST_SHA@ in the verdict is filled in with the sha256 of
# the case's manifest, the way a real verdict cites a real blob.
#
# Usage: bash tests/replay/run.sh
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
REPLAY="$REPO/.github/workflows/replay_sample.py"
fails=0
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

note() { printf '%s\n' "$*"; }

bad() {
  note "FAIL: $*"
  fails=$((fails + 1))
}

# expect_case <case> <expected status> <expected exit code>
expect_case() {
  local case_name="$1" want_status="$2" want_rc="$3"
  local case_dir="$HERE/$case_name"
  local sandbox="$work/$case_name"
  mkdir -p "$sandbox"
  cp -r "$case_dir/manifests" "$sandbox/" 2>/dev/null
  cp -r "$case_dir/verdicts" "$sandbox/"

  local sha=""
  if [ -d "$sandbox/manifests" ]; then
    sha="$(sha256sum "$sandbox"/manifests/*.md | awk '{print $1}' | head -1)"
  fi
  for verdict in "$sandbox"/verdicts/*.md; do
    sed -i "s/@MANIFEST_SHA@/$sha/" "$verdict"
  done

  python3 - "$sandbox" <<'PY' > "$sandbox/sample.json"
import json, os, sys
sandbox = sys.argv[1]
names = sorted(n for n in os.listdir(os.path.join(sandbox, "verdicts")) if n.endswith(".md"))
json.dump({"round": 1, "items": [{"file": "verdicts/" + n, "key": n} for n in names]},
          sys.stdout)
PY

  local out rc status
  out="$(python3 "$REPLAY" --sample "$sandbox/sample.json" \
           --verdicts "$sandbox/verdicts" \
           --manifests "$sandbox/manifests" \
           --out "$sandbox/replay.json" 2>&1)"
  rc=$?
  if [ "$rc" -ne "$want_rc" ]; then
    bad "$case_name: expected exit $want_rc, got $rc: $out"
    return
  fi
  status="$(python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(d['results'][0]['status'])" "$sandbox/replay.json")"
  if [ "$status" != "$want_status" ]; then
    bad "$case_name: expected status $want_status, got $status: $out"
    return
  fi
  note "ok: $case_name -> $status (exit $rc)"
}

expect_case case-consistent        CONSISTENT  0
expect_case case-no-claim-blocks    "NOT-APPLICABLE" 0
expect_case case-coverage-miss      MISMATCH    1
expect_case case-bad-citation       MISMATCH    1
expect_case case-inventory-mismatch MISMATCH    1

if [ "$fails" -ne 0 ]; then
  note "SUMMARY: FAIL ($fails)"
  exit 1
fi
note "SUMMARY: PASS"
exit 0
