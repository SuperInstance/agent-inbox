#!/usr/bin/env bash
set -e
cd ~/agent-inbox/scratch/poc-b76
# tree-keyed variant: columns are tree-hashes, sorted; no commit identity at all
cat > tabletree.py <<'EOF'
import subprocess, sys, hashlib
def git(*a, cwd="repo"):
    return subprocess.run(["git","-C",cwd]+list(a),capture_output=True,text=True).stdout
commits = git("rev-list","HEAD").split()
paths = sorted(set(git("ls-tree","-r","--name-only","HEAD").split()))
cols = {}
for c in commits:
    t = git("rev-parse", f"{c}^{{tree}}").strip()
    blobs = {l.split("\t")[1]: l.split()[2][:7] for l in git("ls-tree","-r",c).strip().splitlines() if l}
    cols[t] = [blobs.get(p,"-") for p in paths]
lines = ["tree | " + " | ".join(paths)]
for t in sorted(cols):
    lines.append(f"{t[:7]} | " + " | ".join(cols[t]))
table = "\n".join(lines)+"\n"
open(sys.argv[1],"w").write(table)
print(f"tree-table sha256: {hashlib.sha256(table.encode()).hexdigest()[:16]}")
EOF
echo "=== rebase side onto main (new commit hashes, same reachable blobs/trees) ==="
cd repo && git rebase --onto HEAD~1 HEAD~2 side >/dev/null 2>&1 || git rebase --onto a74b93a 7466899 side
git checkout -q side && ls
cd .. && python3 tabletree.py TABLET-rebased.md
echo "--- original linear repo2 tree-table ---"
sed 's/cwd="repo"/cwd="repo2"/' tabletree.py > tabletree2.py && python3 tabletree2.py TABLET-linear.md
echo "=== Q2: merge arbitration in the table ==="
grep -n "9fed76a" TABLE-merge.md
echo "(merge row cells = plain blob hashes; which parent each cell CAME FROM is not in the cell)"