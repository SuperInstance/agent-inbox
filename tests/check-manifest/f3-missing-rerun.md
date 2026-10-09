# EXPECT: RERUN FILE MISS, exit 1 (script absent at repo/path)

## claim: f3-missing-rerun
claims: f3-missing-rerun
says: rerun names a script that does not exist
repo: scratch
path: poc-pushrace
commit: b9c90add9831903ff53f146a723dc77427259452
rerun: python3 no_such_script_ever.py
