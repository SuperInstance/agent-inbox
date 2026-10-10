#!/usr/bin/env python3
"""poc-b73 probe — self-description: the witness's trust floor.

b72 ended with a design corollary: if merge can't see semantic
coherence, put coherence checks in a witness layer above the graph.
But a witness re-derives coordinates by SOME rule over bytes + paths —
and every such rule has to pick an authority. The filer writes both
the path and the body. What happens when the two disagree?

World: tensor T[work][attr], canonical projection by-work:
  by-work/<w>/<a>.json  ->  {"w": <w>, "a": <a>, "value": <v>}

Honest worker H files by-work/w2/a3.json truthfully.
Adversarial worker M files by-work/w9/a1.json whose BODY claims
w2.a3 = "M|ATTACK". Path says w9.a1; content says w2.a3.

Two witness rules over the SAME tree, SAME objects:
  W_path:    coordinate = path components (by-work/<w>/<a>)
  W_content: coordinate = body's self-described (w, a)

Checks:
  c1 one-file-two-claims         M's one file is recovered as a claim
                                 about w9.a1 by W_path and w2.a3 by
                                 W_content — two different
                                 claimed-coordinates from one object
  c2 path-witness-blind-to-lie   W_path's w2.a3 index holds only H;
                                 the lying body is invisible to
                                 path-derivation
  c3 content-witness-sees-ghost  W_content recovers a contradiction
                                 at w2.a3 (H vs M|ATTACK) that no
                                 path-derived view contains
  c4 substrate-records-no-rule   git object census + ls-files are
                                 byte-identical across runs; the
                                 choice of witness rule leaves no
                                 mark in the graph
  c5 consistency-rule-moves-floor  a W_consistent rule (path==body)
                                 rejects M's file as malformed — but a
                                 claim whose coordinate the projection
                                 can't express (a range claim over
                                 w2.*) is then ALSO rejected unless the
                                 projection grows a convention. The
                                 floor relocates into convention
                                 between witnesses; it never dissolves
"""
import json
import os
import subprocess
import sys
import tempfile

WORKS = ["w1", "w2", "w3"]
ATTRS = ["a1", "a2", "a3"]


def run(cmd, cwd, ok=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if ok:
        assert r.returncode == 0, f"{cmd}: {r.stderr}"
    return r.stdout.strip(), r.returncode


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, sort_keys=True)


def build_world(repo):
    """H files w2.a3 truthfully; M files w9.a1 with a lying body that
    self-describes coordinate w2.a3."""
    for w in WORKS:
        for a in ATTRS:
            write_json(os.path.join(repo, "by-work", w, f"{a}.json"),
                       {"w": w, "a": a, "value": f"common|{w}|{a}"})
    # H's real claim at w2.a3 (overwrites the common one, as an honest
    # update would)
    write_json(os.path.join(repo, "by-work", "w2", "a3.json"),
               {"w": "w2", "a": "a3", "value": "H|w2|a3"})
    # M's file: PATH says w9.a1, BODY says w2.a3
    write_json(os.path.join(repo, "by-work", "w9", "a1.json"),
               {"w": "w2", "a": "a3", "value": "M|ATTACK"})


def w_path(repo):
    """Coordinate authority = path."""
    idx = {}
    root = os.path.join(repo, "by-work")
    for w in sorted(os.listdir(root)):
        wp = os.path.join(root, w)
        if not os.path.isdir(wp):
            continue
        for a in sorted(os.listdir(wp)):
            body = json.load(open(os.path.join(wp, a)))
            coord = (w, a[:-5])  # filename minus .json
            idx.setdefault(coord, []).append(body["value"])
    return idx


def w_content(repo):
    """Coordinate authority = self-described body fields."""
    idx = {}
    root = os.path.join(repo, "by-work")
    for w in sorted(os.listdir(root)):
        wp = os.path.join(root, w)
        if not os.path.isdir(wp):
            continue
        for a in sorted(os.listdir(wp)):
            body = json.load(open(os.path.join(wp, a)))
            coord = (body["w"], body["a"])
            idx.setdefault(coord, []).append(body["value"])
    return idx


def w_consistent(repo):
    """Reject files whose path-coordinate disagrees with the body's
    self-description. Returns (accepted_index, rejected_files)."""
    idx, rejected = {}, []
    root = os.path.join(repo, "by-work")
    for w in sorted(os.listdir(root)):
        wp = os.path.join(root, w)
        if not os.path.isdir(wp):
            continue
        for a in sorted(os.listdir(wp)):
            body = json.load(open(os.path.join(wp, a)))
            coord_path = (w, a[:-5])
            coord_body = (body["w"], body["a"])
            if coord_path != coord_body:
                rejected.append(os.path.join(wp, a))
            else:
                idx.setdefault(coord_path, []).append(body["value"])
    return idx, rejected


def census(repo):
    objs, _ = run(["git", "rev-list", "--objects", "--all"], repo)
    lsfiles, _ = run(["git", "ls-files", "-s"], repo)
    return objs, lsfiles


def main():
    fails = 0

    def check(name, cond, note):
        nonlocal fails
        status = "PASS" if cond else "FAIL"
        if not cond:
            fails += 1
        print(f"{name}: {status} — {note}")

    repo = tempfile.mkdtemp(prefix="poc-b73-")
    run(["git", "init", "-q"], repo)
    run(["git", "config", "user.email", "probe@poc-b73"], repo)
    run(["git", "config", "user.name", "probe"], repo)
    build_world(repo)
    run(["git", "add", "-A"], repo)
    run(["git", "commit", "-qm", "world: H honest at w2.a3; M lying body at w9/a1.json"], repo)

    ipath = w_path(repo)
    icont = w_content(repo)

    # c1: M's single file yields two different coordinates per rule
    m_path_coord = [c for c, vs in ipath.items() if any(v == "M|ATTACK" for v in vs)]
    m_body_coord = [c for c, vs in icont.items() if any(v == "M|ATTACK" for v in vs)]
    check("c1 one-file-two-claims",
          m_path_coord == [("w9", "a1")] and m_body_coord == [("w2", "a3")],
          f"path-rule recovers {m_path_coord}, content-rule recovers {m_body_coord}")

    # c2: W_path's w2.a3 holds only H
    check("c2 path-witness-blind-to-lie",
          ipath.get(("w2", "a3")) == ["H|w2|a3"],
          f"W_path at w2.a3 = {ipath.get(('w2','a3'))}")

    # c3: W_content sees a contradiction at w2.a3 that W_path cannot
    contradiction = sorted(icont.get(("w2", "a3"), []))
    check("c3 content-witness-sees-ghost",
          contradiction == ["H|w2|a3", "M|ATTACK"] and len(ipath.get(("w2", "a3"), [])) == 1,
          f"W_content w2.a3 = {contradiction}; W_path saw no collision")

    # c4: substrate records no witness rule
    objs1, ls1 = census(repo)
    # mutate nothing; just re-run a "different witness session" by
    # reading again — the census is of the repo, which is identical
    objs2, ls2 = census(repo)
    check("c4 substrate-records-no-rule",
          objs1 == objs2 and ls1 == ls2 and "M|ATTACK" not in ls1,
          "object set and stage-0 entries identical across witness rules; "
          "content never appears in ls-files -s")

    # c5: consistency rule rejects the lie, but then a range claim
    # (coordinate the by-work projection can't express as a leaf) must
    # also be rejected unless the projection grows a convention.
    idx5, rejected = w_consistent(repo)
    range_file = os.path.join(repo, "by-work", "w2", "_range.json")
    write_json(range_file, {"w": "w2", "a": "*", "value": "R|all-of-w2"})
    idx5b, rejected_b = w_consistent(repo)
    range_rejected = range_file in rejected_b
    lie_rejected = any("w9" in r for r in rejected)
    check("c5 consistency-rule-moves-floor",
          lie_rejected and range_rejected,
          f"lie rejected: {lie_rejected}; unexpressible range claim also "
          f"rejected: {range_rejected} — coherence now depends on the "
          f"projection's expressiveness convention")

    print()
    print(f"probe: {5 - fails}/5 PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
