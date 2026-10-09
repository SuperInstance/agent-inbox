# EXPECT: INVENTORY MISMATCH, exit 1 (claims: line omits f2-bad-commit)

## claim: f1-ok
claims: f1-ok
says: filler
repo: scratch
commit: b9c90add9831903ff53f146a723dc77427259452
rerun: python3 poc_stagger.py

## claim: f2-bad-commit
says: commit does not exist anywhere
repo: scratch
commit: 0000000000000000000000000000000000000001
rerun: python3 x.py
