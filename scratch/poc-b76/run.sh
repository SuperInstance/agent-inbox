#!/usr/bin/env bash
set -e
cd ~/agent-inbox/scratch/poc-b76
python3 table.py TABLE-merge.md
cat TABLE-merge.md
echo "--- construct DIFFERENT dag with same final tree ---"
rm -rf repo2
git init -q repo2
cd repo2
git config user.email p@b76; git config user.name p; git config commit.gpgsign false
echo v1 > a.txt; echo base > b.txt; echo x > c.txt; git add .; git commit -qm "d1"
echo side > b.txt; git add .; git commit -qm "d2: b change first"
echo v2 >> a.txt; git add .; git commit -qm "d3: a grows"
echo mainline > c.txt; git add .; git commit -qm "d4: c last"
git log --oneline | head -5
cd ..
sed 's/cwd="repo"/cwd="repo2"/' table.py > table2.py
python3 table2.py TABLE-linear.md
echo "--- final trees identical? ---"
git -C repo rev-parse HEAD^{tree}
git -C repo2 rev-parse HEAD^{tree}
echo "--- table hashes ---"
sha256sum TABLE-merge.md TABLE-linear.md