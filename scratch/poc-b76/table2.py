#!/usr/bin/env python3
"""table.py — the spreadsheet projection over a git DAG.

Renders rows=(blob-path), cols=(commits reachable from HEAD),
cells=blob-hash-or-'-'. Pure read of objects; no git command but
rev-list + cat-file. The output table is itself hashed; that hash
is the pin you spin around.
"""
import subprocess, sys, hashlib

def git(*a, cwd="repo2"):
    return subprocess.run(["git","-C",cwd]+list(a),
                          capture_output=True,text=True).stdout

commits = git("rev-list","HEAD").split()          # DAG order
paths = sorted(set(git("ls-tree","-r","--name-only","HEAD").split()))

lines = ["commit | " + " | ".join(p for p in paths)]
for c in commits:
    blobs = {l.split("\t")[1]: l.split()[2] for l in
             git("ls-tree","-r",c).strip().splitlines() if l}
    short = git("log","-1","--format=%h",c).strip()
    lines.append(f"{short} | " + " | ".join(
        (blobs.get(p,"-")[:7] or "-") for p in paths))

table = "\n".join(lines)+"\n"
open(sys.argv[1] if len(sys.argv)>1 else "TABLE.md","w").write(table)
print(f"table sha256: {hashlib.sha256(table.encode()).hexdigest()[:16]}")
