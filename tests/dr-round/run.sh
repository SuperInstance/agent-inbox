#!/usr/bin/env bash
# Regression suite for the disputant's drand beacon parser.
#
# The CI failure this guards against: drand moved its public route from
# /chains/{hash}/public/latest to /v2/chains/{hash}/rounds/latest, the old
# route answered 404, `curl -sf` threw away the body of an HTTP error, and
# the JSON parser was handed an empty string:
#
#     json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
#
# Every fixture below is a body the beacon (or something wearing the
# beacon's uniform) can hand back. The parser must name the failure in
# plain words, exit non-zero, and never raise a traceback.
#
# Usage: bash tests/dr-round/run.sh
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
DR="$REPO/.github/workflows/dr_round.py"
fails=0

note() { printf '%s\n' "$*"; }

bad() {
  note "FAIL: $*"
  fails=$((fails + 1))
}

# expect_ok <fixture> <expected round>
expect_ok() {
  local fixture="$1" want="$2" out rc
  out="$(python3 "$DR" --from-file "$HERE/$fixture" 2>&1)"
  rc=$?
  if [ "$rc" -ne 0 ]; then
    bad "$fixture: expected exit 0, got $rc: $out"
    return
  fi
  if ! printf '%s' "$out" | grep -q "drand_round=$want"; then
    bad "$fixture: expected drand_round=$want, got: $out"
    return
  fi
  if printf '%s' "$out" | grep -q "Traceback"; then
    bad "$fixture: raised a traceback: $out"
    return
  fi
  note "ok: $fixture -> drand_round=$want"
}

# expect_fail <fixture> <expected substring>
expect_fail() {
  local fixture="$1" want="$2" out rc
  out="$(python3 "$DR" --from-file "$HERE/$fixture" 2>&1)"
  rc=$?
  if [ "$rc" -eq 0 ]; then
    bad "$fixture: expected a non-zero exit, got 0: $out"
    return
  fi
  if ! printf '%s' "$out" | grep -qi -- "$want"; then
    bad "$fixture: expected the failure to mention '$want', got: $out"
    return
  fi
  if printf '%s' "$out" | grep -q "Traceback"; then
    bad "$fixture: raised a traceback: $out"
    return
  fi
  note "ok: $fixture -> refused, named the failure"
}

expect_ok ok.json 35176129
expect_fail empty.txt "empty body"
expect_fail html-error.html "not JSON"
expect_fail not-json.txt "not JSON"
expect_fail missing-round.json "no 'round' field"
expect_fail round-not-int.json "not an integer"

# the exact CI shape: an HTTP error whose body `curl -sf` would discard.
out="$(python3 "$DR" --from-file "$HERE/html-error.html" --status 404 2>&1)"
rc=$?
if [ "$rc" -eq 0 ]; then
  bad "http-404: expected a non-zero exit, got 0: $out"
elif ! printf '%s' "$out" | grep -q "HTTP 404"; then
  bad "http-404: expected the failure to name the HTTP status, got: $out"
elif printf '%s' "$out" | grep -q "Traceback"; then
  bad "http-404: raised a traceback: $out"
else
  note "ok: http-404 -> refused, named the status"
fi

if [ "$fails" -ne 0 ]; then
  note "SUMMARY: FAIL ($fails)"
  exit 1
fi
note "SUMMARY: PASS"
exit 0
