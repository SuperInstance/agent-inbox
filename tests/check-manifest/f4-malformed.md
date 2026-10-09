# EXPECT: MALFORMED, exit 1 (claim block has no commit: line)

## claim: f4-malformed
claims: f4-malformed
says: no commit field at all
repo: scratch
rerun: python3 x.py
