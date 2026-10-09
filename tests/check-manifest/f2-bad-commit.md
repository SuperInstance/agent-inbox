# EXPECT: COMMIT MISS on f2-bad-commit, exit 1

## claim: f1-ok
claims: f1-ok, f2-bad-commit
says: filler
repo: scratch
path: poc-pushrace
commit: b9c90add9831903ff53f146a723dc77427259452
rerun: python3 poc_stagger.py

## claim: f2-bad-commit
says: all-zero-ish object id
repo: scratch
commit: 0000000000000000000000000000000000000001
rerun: python3 x.py
