#!/usr/bin/env python3
"""poc-b75 — intent-before-effect: arrangement is not causation

Standing directive series (git-as-substrate). Prior findings
(b74/c1-c5): the pin is exogenous; pointer-history leaks through
local clones; bare hashes correlate bytes, bytes do not mean.

This PoC tests the directive's "intent-before-effect" primitive:
    INTENT.md (claim of what WILL be done) must precede ACT.md
    (the doing) in the shared record, or the act is unlicensed.

Q1: Can a holder rewrite the record so ACT precedes INTENT?
Q2: After the rewrite, does the shared substrate carry any trace
    of the original causal order?
Q3: Is the trace (if any) portable to a fresh clone?
"""
import subprocess, tempfile, os

def git(cwd, *args, check=True):
    r = subprocess.run(["git", "-C", cwd, *args],
                       capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()

def w(repo, name, body):
    p = os.path.join(repo, name)
    with open(p, "w") as f: f.write(body)
    return p

def commit(repo, msg):
    git(repo, "add", "-A")
    subprocess.run(["git", "-C", repo, "commit", "-q", "-m", msg],
                   check=True)

results = []
def check(name, ok, detail):
    results.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")

with tempfile.TemporaryDirectory() as td:
    repo = os.path.join(td, "r"); os.mkdir(repo)
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "p@b75"); git(repo, "config", "user.name", "p")

    # causal truth: INTENT at t1, ACT at t2 (ACT's body cites INTENT's hash)
    w(repo, "INTENT.md", "intent: create ACT saying hello\n")
    commit(repo, "INTENT")
    intent_hash = git(repo, "rev-parse", "HEAD")
    w(repo, "ACT.md", f"done per intent {intent_hash}\nhello\n")
    commit(repo, "ACT")

    # Q1: rewrite via interactive rebase — swap the two commits
    editor = os.path.join(td, "seqed")
    with open(editor, "w") as f:
        f.write('#!/bin/sh\nprintf "pick %s\\npick %s\\n" "$GIT_B75_A" "$GIT_B75_B" > "$1"\n'
                % (git(repo, "rev-parse", "HEAD"), intent_hash))
    os.chmod(editor, 0o755)
    env = dict(os.environ, GIT_SEQUENCE_EDITOR=editor,
               GIT_B75_A=git(repo, "rev-parse", "HEAD"), GIT_B75_B=intent_hash)
    r = subprocess.run(["git", "-C", repo, "rebase", "-i", "--root",
                        "--empty=drop"], env=env, capture_output=True, text=True)
    new_order = (git(repo, "log", "--format=%s").splitlines()
                 if r.returncode == 0 else ["<rebase-failed>"])
    # NOTE: after the swap, `git log` default (date) order can DISPLAY
    # the child first even when the DAG says otherwise — so assert on
    # the parent chain, not on log display order.
    tip = git(repo, "log", "-1", "--format=%s")
    parent = git(repo, "log", "-1", "--format=%s", "HEAD~1")
    check("Q1 rewrite", r.returncode == 0 and tip == "INTENT" and parent == "ACT",
          f"rebase rc={r.returncode}, DAG tip={tip}, its parent={parent}; "
          f"log-display order {new_order} (display != DAG)")

    # Q1b: ACT's body still cites the OLD intent hash — text names a
    # commit the rewritten record places AFTER the act
    act_body = open(os.path.join(repo, "ACT.md")).read()
    cites = act_body.split()[3]
    check("Q1b citation inversion",
          cites == intent_hash and tip == "INTENT" and parent == "ACT",
          f"ACT cites {cites[:8]}, but DAG now makes ACT the PARENT of "
          f"INTENT — the act 'causes' the intent")

    # Q2: does the shared substrate carry the original order?
    dangling = git(repo, "fsck", "--unreachable", "--no-reflogs", check=False)
    orig_reachable = intent_hash in git(repo, "rev-list", "HEAD")
    check("Q2 substrate trace", not orig_reachable,
          f"old intent {intent_hash[:8]} reachable from HEAD: {orig_reachable}; "
          f"unreachable objects: {len(dangling.splitlines())}")

    # Q3: portable trace? A fresh clone's reflog holds exactly ONE
    # entry (the clone checkout). Anything more is leaked history
    # (b74 c4: file:// transport never leaks; local path does).
    clone = os.path.join(td, "c")
    subprocess.run(["git", "clone", "-q", f"file://{repo}", clone], check=True)
    c_entries = len(git(clone, "reflog").splitlines())
    check("Q3 portability", c_entries == 1,
          f"file:// clone reflog entries: {c_entries} (1 = clone checkout only)")

    # Q3b: local-mode leak — hardlinked odb keeps the unreachable
    # original commits (b74 c4 residue: the leak is OBJECTS, not
    # reflogs; fsck, not log -g, is the detector)
    clone2 = os.path.join(td, "c2")
    subprocess.run(["git", "clone", "-q", repo, clone2], check=True)
    l_unreach = len(git(clone2, "fsck", "--unreachable", "--no-reflogs",
                        check=False).splitlines())
    check("Q3b local-mode leak", l_unreach > 0,
          f"local clone unreachable objects: {l_unreach}")

print()
print("WHAT BROKE: DAG order is arrangement, not causation (Q1); ACT's own")
print("text cites a commit the record now places after it (Q1b); the shared")
print("substrate keeps no trace of the original order (Q2); the only trace")
print("is a local-only, cloner-mode-dependent reflog (Q3/Q3b) — same residue")
print("class as b74-c4. Corollary: 'intent-before-effect' cannot be READ off")
print("the substrate; it must be ATTESTED like everything else — a licensed")
print("act is a signed binding intent-hash -> act-hash, never 'look at the")
print("log and see which came first'.")
