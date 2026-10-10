#!/usr/bin/env python3
"""poc-b71 probe — tensor views: the spreadsheet, not the tree.

World: a dataset as a tiny tensor T[work][attr] (4 works x 3 attrs).
Two honest serializations into git trees: BY-WORK (work dirs containing
attr files) and BY-ATTR (attr dirs containing work files). Same tensor,
same blobs, different trees. What can the address layer say about
"the dataset" — and what requires a walk?

Checks:
  c1 same-content-different-tree  blob sets identical, root trees differ
  c2 no-canonical-dataset-address  three shapes -> three root hashes
  c3 query-agreement-is-a-walk     same answer, provable only by walking
  c4 append-shape-depends-on-projection  one event, two diff narratives
  c5 projection-choice-is-an-event two honest serializers, no algebra
                                   distinguishes same-tensor from
                                   different-dataset without a leaf walk
"""
import os
import shutil
import subprocess
import sys
import tempfile

WORKS = ["w1", "w2", "w3", "w4"]
ATTRS = ["a1", "a2", "a3"]
VAL = {(w, a): f"{w}|{a}" for w in WORKS for a in ATTRS}


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    assert r.returncode == 0, f"{cmd}: {r.stderr}"
    return r.stdout.strip()


def materialize(repo, shape):
    """Write the tensor to disk under a chosen projection.

    shape: 'work'        -> by-work/<w>/<a>
           'attr'        -> by-attr/<a>/<w>
           'work-prefixed' -> by-work/work-<w>/<a>   (serializer S2's choice)
           'attr-prefixed' -> by-attr/attr-<a>/<w>
    """
    for w in WORKS:
        for a in ATTRS:
            if shape == "work":
                p = os.path.join(repo, "by-work", w, a)
            elif shape == "attr":
                p = os.path.join(repo, "by-attr", a, w)
            elif shape == "work-prefixed":
                p = os.path.join(repo, "by-work", f"work-{w}", a)
            elif shape == "attr-prefixed":
                p = os.path.join(repo, "by-attr", f"attr-{a}", w)
            else:
                raise ValueError(shape)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w") as f:
                f.write(VAL[(w, a)] + "\n")


def clean(repo):
    for entry in os.listdir(repo):
        if entry != ".git":
            p = os.path.join(repo, entry)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)


def snapshot(repo):
    """git add -A; write-tree; return (root_tree, {path: blob_hash})."""
    run(["git", "add", "-A"], repo)
    tree = run(["git", "write-tree"], repo)
    leaves = {}
    out = run(["git", "ls-tree", "-r", tree], repo)
    for line in out.splitlines():
        _, _, h, path = line.split(None, 3)
        leaves[path] = h
    return tree, leaves


def leaf_walk_same(leaves_a, leaves_b):
    """Full leaf walk comparing tensor CONTENT regardless of path shape.

    Map each leaf back to its (work, attr) coordinates by value, since
    values are unique per cell. Returns (same: bool, steps: int).
    """
    steps = 0
    cells_a, cells_b = {}, {}
    for path, h in leaves_a.items():
        steps += 1
        content = run(["git", "cat-file", "blob", h], repo_global)
        cells_a[content.strip()] = h
    for path, h in leaves_b.items():
        steps += 1
        content = run(["git", "cat-file", "blob", h], repo_global)
        cells_b[content.strip()] = h
    return cells_a == cells_b, steps


repo_global = None  # set in main; leaf walks read blobs from here


def query(tree_leaves, work, attr, want):
    """Answer work.attr from one projection's leaves."""
    suffix = f"|{attr}"
    prefix = f"{work}|"
    for path, h in tree_leaves.items():
        # path shape differs; locate by content
        content = run(["git", "cat-file", "blob", h], repo_global)
        if content.startswith(prefix) and content.strip().endswith(suffix):
            return content.strip() == want
    return False


def main():
    global repo_global
    results = {}
    tmp = tempfile.mkdtemp(prefix="poc-b71-")
    repo = os.path.join(tmp, "repo")
    os.makedirs(repo)
    run(["git", "init", "-q"], repo)
    repo_global = repo

    # --- c1: same content, different tree ---
    clean(repo); materialize(repo, "work")
    t_work, leaves_work = snapshot(repo)
    clean(repo); materialize(repo, "attr")
    t_attr, leaves_attr = snapshot(repo)
    same_blobs = sorted(leaves_work.values()) == sorted(leaves_attr.values())
    results["c1 same-content-different-tree"] = (
        same_blobs and t_work != t_attr
    )

    # --- c2: no canonical dataset address ---
    clean(repo); materialize(repo, "work-prefixed")
    t_wp, leaves_wp = snapshot(repo)
    results["c2 no-canonical-dataset-address"] = (
        len({t_work, t_attr, t_wp}) == 3
        and sorted(leaves_wp.values()) == sorted(leaves_work.values())
    )

    # --- c3: query agreement is a walk ---
    want = VAL[("w2", "a3")]
    q_work = query(leaves_work, "w2", "a3", want)
    q_attr = query(leaves_attr, "w2", "a3", want)
    # git offers no relation between t_work and t_attr; agreement is
    # established only by walking both leaf sets (count the reads).
    same, steps = leaf_walk_same(leaves_work, leaves_attr)
    results["c3 query-agreement-is-a-walk"] = (
        q_work and q_attr and same and steps == len(leaves_work) + len(leaves_attr)
    )

    # --- c4: append shape depends on projection ---
    global WORKS
    WORKS = WORKS + ["w5"]
    VAL[("w5", "a")] = None  # placeholder overwritten below
    for a in ATTRS:
        VAL[("w5", a)] = f"w5|{a}"
    clean(repo); materialize(repo, "work")
    t_work2, _ = snapshot(repo)
    clean(repo); materialize(repo, "attr")
    t_attr2, _ = snapshot(repo)
    diff_work = run(["git", "diff-tree", "--name-status", "-r", t_work, t_work2], repo)
    diff_attr = run(["git", "diff-tree", "--name-status", "-r", t_attr, t_attr2], repo)
    new_dirs_work = len({os.path.dirname(l.split("\t")[-1]) for l in diff_work.splitlines()})
    new_dirs_attr = len({os.path.dirname(l.split("\t")[-1]) for l in diff_attr.splitlines()})
    results["c4 append-shape-depends-on-projection"] = (
        sorted(diff_work.splitlines()) != sorted(diff_attr.splitlines())
        and new_dirs_work == 1      # by-work: one new directory w5/
        and new_dirs_attr == 3      # by-attr: three dirs each gain a leaf
    )

    # --- c5: projection choice is an event ---
    # S1 shaped 'work', S2 shaped 'work-prefixed': both honest, same
    # tensor, same blobs. Hash-level comparison says DIFFERENT; only a
    # full leaf walk (a witness act) says same-content.
    hash_level_differs = t_work != t_wp
    # per-level tree hash comparison: no intermediate tree matches either
    out1 = run(["git", "ls-tree", "-r", t_work], repo)
    out2 = run(["git", "ls-tree", "-r", t_wp], repo)
    paths_differ = {l.split(None, 3)[3] for l in out1.splitlines()} != \
                   {l.split(None, 3)[3] for l in out2.splitlines()}
    same_content, steps5 = leaf_walk_same(leaves_work, leaves_wp)
    results["c5 projection-choice-is-an-event"] = (
        hash_level_differs and paths_differ and same_content
    )

    shutil.rmtree(tmp)
    width = max(len(k) for k in results)
    for k, ok in results.items():
        print(f"{'PASS' if ok else 'FAIL'}  {k:<{width}}")
    n = sum(results.values())
    print(f"\n{n}/{len(results)} PASS")
    return 0 if n == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
