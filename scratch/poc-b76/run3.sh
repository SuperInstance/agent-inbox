#!/usr/bin/env bash
set -e
cd ~/agent-inbox/scratch/poc-b76
# repo3: merge DAG with EMPTY side branch (side adds no tree)
rm -rf repo3 repo4
git init -q repo3 && cd repo3
git config user.email p@b76; git config user.name p; git config commit.gpgsign false
echo v1 > a.txt; echo base > b.txt; git add .; git commit -qm "m1: base"          # T0
echo v2 >> a.txt; git add .; git commit -qm "m2: a grows (U)"                     # U
git checkout -q -b side HEAD~1
git commit -q --allow-empty -m "m3: empty side marker"                            # T0 again
git checkout -q main 2>/dev/null || git checkout -q master
echo side > b.txt; git add .; git commit -qm "m4: b on main (AB)"                 # AB
git merge -q --no-ff side -m "m5: merge empty side"
git log --oneline --graph | head -8
cd ..
# repo4: plain linear chain visiting the same trees
git init -q repo4 && cd repo4
git config user.email p@b76; git config user.name p; git config commit.gpgsign false
echo v1 > a.txt; echo base > b.txt; git add .; git commit -qm "l1"
echo v2 >> a.txt; git add .; git commit -qm "l2"
echo side > b.txt; git add .; git commit -qm "l3"
git log --oneline | head -4
cd ..
sed 's/cwd="repo"/cwd="repo3"/' tabletree.py > tt3.py
sed 's/cwd="repo"/cwd="repo4"/' tabletree.py > tt4.py
python3 tt3.py TABLET-merge3.md
python3 tt4.py TABLET-linear4.md
echo "--- collision check ---"
if cmp -s TABLET-merge3.md TABLET-linear4.md; then echo "COLLISION: identical tree-keyed tables, different DAGs"; else diff TABLET-merge3.md TABLET-linear4.md; fi
echo "--- but commit-keyed tables differ (identities diverge) ---"
sed 's/cwd="repo"/cwd="repo3"/' table.py > tc3.py
sed 's/cwd="repo"/cwd="repo4"/' table.py > tc4.py
python3 tc3.py TABLEC-merge3.md && python3 tc4.py TABLEC-linear4.md
sha256sum TABLEC-*.md