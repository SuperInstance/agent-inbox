# Test suite for bin/check-manifest (gate v2). Each fixture names its
# expected result; run: for f in tests/check-manifest/*.md; do
# bin/check-manifest $f; echo "$f -> $?"; done
# Exit codes: 0 = PASS (bankable), 1 = fail-closed, 2 = usage error.

## claim: control-good
claims: control-good
says: minimal valid manifest against the scratch superrepo
repo: scratch
path: poc-pushrace
commit: b9c90add9831903ff53f146a723dc77427259452
rerun: python3 poc_stagger.py
