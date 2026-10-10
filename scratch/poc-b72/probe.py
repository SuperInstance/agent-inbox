#!/usr/bin/env python3
"""poc-b72 probe — convergent shapes: what happens when witness-only
choices meet in one merged graph.

World: two honest workers, A and B, filing claims about the SAME
tensor T[work][attr] into one shared repo. A serializes BY-WORK,
B serializes BY-ATTR. At one coordinate (w2.a3) they either agree
(common|w2|a3) or genuinely disagree (A|w2|a3 vs B|w2|a3). Paths are
disjoint (by-work/w2/a3 vs by-attr/a3/w2).

b71 found shape-choice is an event (witness-only). This tick asks
what happens when TWO such events meet: can the graph see a semantic
collision across shapes? What does a clean merge actually certify?

Checks:
  c1 clean-merge-contradictory-content  genuine sibling merge exits 0
                                        with a real content
                                        contradiction on board
  c2 conflict-invisible-to-the-graph    no git object records the
                                        contradiction; ls-files -u empty
  c3 discovery-is-a-walk                locating the contradiction
                                        costs a full leaf walk (24 reads),
                                        and the object census cannot
                                        distinguish it from agreement
  c4 same-path-does-conflict            control: same shapes DO
                                        conflict -> merge only sees paths
  c5 base-doesnt-help                   real 3-way from a common seeded
                                        base still clean; the semantic
                                        change never touches a shared
                                        path, so the algorithm never
                                        looks at it
"""
import os
import shutil
import subprocess
import sys
import tempfile

WORKS = ["w1", "w2", "w3", "w4"]
ATTRS = ["a1", "a2", "a3"]


def run(cmd, cwd, ok=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if ok:
        assert r.returncode == 0, f"{cmd}: {r.stderr}"
    return r.stdout.strip(), r.returncode


def tensor_val(w, a, who="common"):
    return f"{who}|{w}|{a}"


def write_tree(repo, work_who=None, attr_who=None):
    """Write projections. work_who: dict work->who for w2.a3 override,
    else 'common'. attr_who: same for by-attr. Only projections whose
    who-map is not None are written."""
    for w in WORKS:
        for a in ATTRS:
            if work_who is not None:
                who = work_who.get((w, a), "common")
                p = os.path.join(repo, "by-work", w, a)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w") as f:
                    f.write(tensor_val(w, a, who) + "\n")
            if attr_who is not None:
                who = attr_who.get((w, a), "common")
                p = os.path.join(repo, "by-attr", a, w)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w") as f:
                    f.write(tensor_val(w, a, who) + "\n")


def commit_all(repo, msg):
    run(["git", "add", "-A"], repo)
    run(["git", "commit", "-qm", msg], repo)
    out, _ = run(["git", "rev-parse", "HEAD"], repo)
    return out


def leaves(repo):
    out, _ = run(["git", "ls-tree", "-r", "HEAD"], repo)
    d = {}
    for line in out.splitlines():
        _, _, h, path = line.split(None, 3)
        d[path] = h
    return d


def read_blob(repo, h):
    out, _ = run(["git", "cat-file", "blob", h], repo)
    return out.strip()


def leaf_walk(repo):
    """Full walk: recover coordinates from CONTENT (paths differ per
    projection), report coordinates holding >1 distinct value.
    Returns (contradictions, read_count)."""
    read_count = 0
    by_coord = {}
    for path, h in leaves(repo).items():
        read_count += 1
        content = read_blob(repo, h)
        parts = content.split("|")
        if len(parts) != 3:
            continue  # non-claim blob (e.g. housekeeping files)
        who, w, a = parts
        by_coord.setdefault((w, a), set()).add(content)
    return [c for c, vs in by_coord.items() if len(vs) > 1], read_count


def obj_count(repo):
    out, _ = run(["git", "cat-file", "--batch-all-objects",
                  "--batch-check=%(objectname)"], repo)
    return len(out.split())


def fresh_repo(tmp, name):
    repo = os.path.join(tmp, name)
    os.makedirs(repo)
    run(["git", "init", "-q"], repo)
    run(["git", "config", "user.email", "probe@poc-b72"], repo)
    run(["git", "config", "user.name", "probe"], repo)
    return repo


def seed_base(repo):
    """An empty-root commit so a and b are genuine siblings."""
    run(["git", "commit", "-q", "--allow-empty", "-m", "base: empty root"],
        repo)
    out, _ = run(["git", "rev-parse", "HEAD"], repo)
    return out


def build_merge_scenario(tmp, name, contra):
    """Sibling branches from an empty root: a adds by-work, b adds
    by-attr, merged on b. contra=True makes w2.a3 disagree."""
    repo = fresh_repo(tmp, name)
    base = seed_base(repo)
    a_map = {("w2", "a3"): "A"} if contra else {}
    b_map = {("w2", "a3"): "B"} if contra else {}
    run(["git", "checkout", "-q", "-b", "a", base], repo)
    write_tree(repo, work_who=a_map)
    commit_all(repo, "A: claims filed by-work")
    run(["git", "checkout", "-q", "-b", "b", base], repo)
    write_tree(repo, attr_who=b_map)
    commit_all(repo, "B: same claims by-attr")
    out, rc = run(["git", "merge", "--no-edit", "a"], repo, ok=False)
    return repo, rc, out


def main():
    results = {}
    tmp = tempfile.mkdtemp(prefix="poc-b72-")

    # ============ c1 + c2: the contradictory sibling merge ============
    repo, rc, out = build_merge_scenario(tmp, "contra", True)
    contra, _ = leaf_walk(repo)
    merged_clean = rc == 0 and "CONFLICT" not in out
    results["c1 clean-merge-contradictory-content"] = (
        merged_clean and contra == [("w2", "a3")]
    )

    unmerged, _ = run(["git", "ls-files", "-u"], repo)
    lv = leaves(repo)
    both_present = (
        read_blob(repo, lv["by-work/w2/a3"]) == "A|w2|a3"
        and read_blob(repo, lv["by-attr/a3/w2"]) == "B|w2|a3"
    )
    objs, _ = run(["git", "cat-file", "--batch-all-objects",
                   "--batch-check=%(objecttype)"], repo)
    types = set(objs.split())
    results["c2 conflict-invisible-to-the-graph"] = (
        unmerged == "" and both_present and types <= {"blob", "tree", "commit"}
    )

    # ============ c3: discovery is a walk; census is blind ============
    contra3, reads = leaf_walk(repo)
    repo_agree, rc_a, _ = build_merge_scenario(tmp, "agree", False)
    n_contra, n_agree = obj_count(repo), obj_count(repo_agree)
    results["c3 discovery-is-a-walk"] = (
        contra3 == [("w2", "a3")]
        and reads == 24
        and abs(n_contra - n_agree) <= 1
    )

    # ============ c4: control — same shape DOES conflict ============
    # Base seeds by-work with common values. a flips w2.a3 to A's;
    # b flips the SAME path to B's. Modify/modify must collide.
    repo4 = fresh_repo(tmp, "samepath")
    run(["git", "checkout", "-q", "-b", "base"], repo4)
    write_tree(repo4, work_who={})
    base4 = commit_all(repo4, "base: claims by-work (common)")
    run(["git", "checkout", "-q", "-b", "a", base4], repo4)
    write_tree(repo4, work_who={("w2", "a3"): "A"})
    commit_all(repo4, "a: A's value at w2.a3")
    run(["git", "checkout", "-q", "-b", "b", base4], repo4)
    write_tree(repo4, work_who={("w2", "a3"): "B"})
    commit_all(repo4, "b: B's value at w2.a3")
    _, rc4 = run(["git", "merge", "--no-edit", "a"], repo4, ok=False)
    unmerged4, _ = run(["git", "ls-files", "-u"], repo4)
    results["c4 same-path-does-conflict"] = rc4 != 0 and unmerged4 != ""

    # ============ c5: real 3-way from a seeded base still clean ======
    # Base holds by-work/common. a adds an unrelated file; b adds
    # by-attr with B's value at w2.a3 (semantic change vs base, all
    # new paths). Genuine 3-way merge runs; no shared path touched.
    repo5 = fresh_repo(tmp, "threeway")
    run(["git", "checkout", "-q", "-b", "base"], repo5)
    write_tree(repo5, work_who={})
    base5 = commit_all(repo5, "base: claims by-work (common)")
    run(["git", "checkout", "-q", "-b", "a", base5], repo5)
    with open(os.path.join(repo5, "README"), "w") as f:
        f.write("a-side: housekeeping only\n")
    commit_all(repo5, "a: housekeeping")
    run(["git", "checkout", "-q", "-b", "b", base5], repo5)
    write_tree(repo5, work_who={}, attr_who={("w2", "a3"): "B"})
    commit_all(repo5, "b: by-attr view, B at w2.a3")
    merge_out5, rc5 = run(["git", "merge", "--no-edit", "a"], repo5, ok=False)
    unmerged5, _ = run(["git", "ls-files", "-u"], repo5)
    contra5, _ = leaf_walk(repo5)
    three_way_ran = "merge" in merge_out5.lower() or rc5 == 0
    results["c5 base-doesnt-help"] = (
        three_way_ran and rc5 == 0 and unmerged5 == ""
        and contra5 == [("w2", "a3")]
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
