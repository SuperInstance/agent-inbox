import subprocess, sys, hashlib
def git(*a, cwd="repo2"):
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
