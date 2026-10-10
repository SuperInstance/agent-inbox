#!/usr/bin/env python3
"""poc-b74 probe — nexus addressing: the pin is exogenous.

Standing list: hashes as correlation points, pins to spin around.
b73 closed with: trust bottoms out in convention, not derivation.
The nexus is where that claim meets content-addressing head-on.

World: agents correlate artifacts across time and repos by content
hash. Git hands them this for free: the object database is keyed by
hash. So the nexus SHOULD be the purest substrate-native primitive.
Five micro-questions about what the pin can and cannot do.

Checks:
  c1 one-pin-two-entries         same bytes at two paths in one tree
                                 -> ONE blob object, two tree entries.
                                 The pin correlates; paths are free.
  c2 pin-is-bytes-not-meaning    meaning-preserving byte change -> new
                                 pin; byte-identical content under two
                                 intents -> one pin. The address is an
                                 address of bytes, never of meaning.
  c3 self-pin-impossible         a blob that names its own pin requires
                                 H(C(P)) == P: a fixed point of the blob
                                 hash. Naive iteration P_{n+1}=H(C(P_n))
                                 does not converge; the requirement is
                                 circular. Content can carry a pin only
                                 by naming something OUTSIDE itself.
  c4 exogenous-pin-history-local a name-tag is the conventional carrier
                                 of "which hash is the nexus". It can be
                                 force-moved; the move leaves no reflog
                                 in ANY clone — but the abandoned
                                 annotated-tag OBJECT leaks into
                                 default LOCAL clones (hardlinked odb)
                                 while a file:// transport clone never
                                 fetches it. Whether pointer history
                                 leaks depends on the other side's
                                 clone mode, not on your move.
  c5 byte-equality-is-not-intent two independent repos file an empty
                                 INTENT.md (same name, same bytes),
                                 meaning carried only in commit message.
                                 Blob AND tree hash identical; commits
                                 differ. Identical pins cannot certify
                                 intended correlation — the empty blob
                                 e69de29b is the shared nexus of every
                                 unrelated empty file ever committed.
"""
import subprocess
import sys
import tempfile

EMPTY_SHA1 = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"

CHECKS = []


def check(fn):
    CHECKS.append(fn)
    return fn


def run(cmd, cwd=None, ok=True, stdin=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                       input=stdin)
    if ok:
        assert r.returncode == 0, f"{cmd}: {r.stderr}"
    return r.stdout.strip()


def rc_of(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True).returncode


def git_init(path):
    run(["git", "init", "-q", path])
    run(["git", "-C", path, "config", "user.email", "probe@poc-b74"])
    run(["git", "-C", path, "config", "user.name", "probe"])
    run(["git", "-C", path, "config", "commit.gpgsign", "false"])


def commit_all(path, msg):
    run(["git", "-C", path, "add", "-A"])
    run(["git", "-C", path, "commit", "-q", "-m", msg])
    return run(["git", "-C", path, "rev-parse", "HEAD"])


def hash_blob(content):
    return run(["git", "hash-object", "-t", "blob", "--stdin"],
               stdin=content)


def obj_types(repo):
    out = run(["git", "-C", repo, "cat-file", "--batch-all-objects",
               "--batch-check=%(objecttype)"])
    return out.splitlines()


@check
def c1_one_pin_two_entries():
    with tempfile.TemporaryDirectory() as td:
        repo = f"{td}/r"
        git_init(repo)
        content = "the correlated bytes\n"
        for p in ("nexus/a.txt", "nexus/b.txt"):
            fp = f"{repo}/{p}"
            run(["mkdir", "-p", fp.rsplit("/", 1)[0]])
            with open(fp, "w") as f:
                f.write(content)
        commit_all(repo, "two entries, one blob")
        out = run(["git", "-C", repo, "ls-tree", "-r", "HEAD"])
        entries = [l.split() for l in out.splitlines()]
        blob_entries = [e for e in entries if e[1] == "blob"]
        assert len(blob_entries) == 2, out
        assert blob_entries[0][2] == blob_entries[1][2], out
        types = obj_types(repo)
        assert types.count("blob") == 1, types
        assert types.count("tree") == 2, types   # nexus/ + root
        assert types.count("commit") == 1, types
        return (f"two entries share blob {blob_entries[0][2][:8]}; "
                f"exactly 1 blob + 2 trees + 1 commit in the odb")


@check
def c2_pin_is_bytes_not_meaning():
    h1 = hash_blob("temp: 21C\n")
    h2 = hash_blob("temp: 21.0C\n")          # same-ish meaning, new bytes
    assert h1 != h2
    with tempfile.TemporaryDirectory() as td:
        r1, r2 = f"{td}/a", f"{td}/b"
        for r in (r1, r2):
            git_init(r)
        payload = "Z" * 20 + "\n"
        for r, p in ((r1, "ckpt/series-1.bin"), (r2, "decoy/series-1.bin")):
            fp = f"{r}/{p}"
            run(["mkdir", "-p", fp.rsplit("/", 1)[0]])
            with open(fp, "w") as f:
                f.write(payload)
        c1 = commit_all(r1, "checkpoint of the run series")
        c2 = commit_all(r2, "decoy planted for adversary audit")
        ha = hash_blob(payload)
        hb1 = run(["git", "-C", r1, "rev-parse", "HEAD:ckpt/series-1.bin"])
        hb2 = run(["git", "-C", r2, "rev-parse", "HEAD:decoy/series-1.bin"])
        assert ha == hb1 == hb2
        assert c1 != c2
        return (f"bytes changed -> new pin ({h1[:8]} vs {h2[:8]}); same "
                f"bytes opposite intents -> one pin {ha[:8]}, commits "
                f"{c1[:8]} != {c2[:8]}: bytes correlate, intent doesn't")


@check
def c3_self_pin_impossible():
    def c_of(p):
        return f"nexus-pin: {p}\n"

    p = "0" * 40
    seen = set()
    converged = False
    for _ in range(200):
        p_next = hash_blob(c_of(p))
        if p_next == p or p_next in seen:
            converged = True
            break
        seen.add(p_next)
        p = p_next
    assert not converged, "fixed point found?! report immediately"
    named = EMPTY_SHA1
    embedded = hash_blob(c_of(named))
    assert embedded != named
    return (f"200 iterations P_(n+1)=H(C(P_n)): no fixed point, "
            f"{len(seen)} distinct pins; embedding {named[:8]} rehashes "
            f"to {embedded[:8]} — the named pin never equals the namer's")


@check
def c4_exogenous_pin_history_local():
    with tempfile.TemporaryDirectory() as td:
        origin = f"{td}/origin"
        git_init(origin)
        with open(f"{origin}/v1.txt", "w") as f:
            f.write("version one\n")
        c1 = commit_all(origin, "v1")
        run(["git", "-C", origin, "tag", "-a", "nexus", "-m",
             "nexus -> v1", c1])
        old_tag_obj = run(["git", "-C", origin, "rev-parse", "nexus"])
        assert run(["git", "-C", origin, "rev-parse",
                    "nexus^{commit}"]) == c1
        with open(f"{origin}/v2.txt", "w") as f:
            f.write("version two\n")
        c2 = commit_all(origin, "v2")
        run(["git", "-C", origin, "tag", "-f", "-a", "nexus", "-m",
             "nexus -> v2 (moved)", c2])
        assert run(["git", "-C", origin, "rev-parse",
                    "nexus^{commit}"]) == c2
        # default local clone: odb is hardlinked, abandoned objects leak
        clone_local = f"{td}/clone-local"
        run(["git", "clone", "-q", origin, clone_local])
        assert run(["git", "-C", clone_local, "rev-parse",
                    "nexus^{commit}"]) == c2
        local_keeps = rc_of(["git", "-C", clone_local, "cat-file", "-t",
                             old_tag_obj]) == 0
        # file:// transport clone: only reachable objects are fetched
        clone_tr = f"{td}/clone-transport"
        run(["git", "clone", "-q", f"file://{origin}", clone_tr])
        assert run(["git", "-C", clone_tr, "rev-parse",
                    "nexus^{commit}"]) == c2
        transport_keeps = rc_of(["git", "-C", clone_tr, "cat-file", "-t",
                                 old_tag_obj]) == 0
        assert local_keeps, "expected local clone to leak the old tag object"
        assert not transport_keeps, \
            "transport clone unexpectedly fetched the moved-away tag object"
        # tags aren't reflogged by default: log -g exits 0 with EMPTY
        # output when a ref has no reflog — so assert on content, not rc.
        # Either way the origin's move history (c1) must appear nowhere.
        for cl in (clone_local, clone_tr):
            glog = run(["git", "-C", cl, "log", "-g", "--format=%H",
                        "nexus"])
            assert c1 not in glog.split(), \
                "clone's nexus reflog leaks the moved-away target"
        return (f"tag moved {c1[:8]} -> {c2[:8]}; both clones resolve only "
                f"{c2[:8]}; old tag object {old_tag_obj[:8]}: PRESENT in "
                f"local clone (hardlink odb), ABSENT in file:// clone; "
                f"no nexus reflog shipped (empty log -g both modes), move "
                f"history {c1[:8]} appears nowhere — pointer-history "
                f"leakage depends on the cloner's mode, not the mover's "
                f"intent")


@check
def c5_byte_equality_is_not_intent():
    msgs = ("intent: this file reserves namespace for the ledger module",
            "intent: this file is a decoy to poison namespace squatting")
    commits, trees, blobs = [], set(), set()
    with tempfile.TemporaryDirectory() as td:
        for i, m in enumerate(msgs):
            r = f"{td}/r{i}"
            git_init(r)
            open(f"{r}/INTENT.md", "w").close()  # empty file
            commit_all(r, m)
            commits.append(run(["git", "-C", r, "rev-parse", "HEAD"]))
            blobs.add(run(["git", "-C", r, "rev-parse", "HEAD:INTENT.md"]))
            trees.add(run(["git", "-C", r, "rev-parse", "HEAD^{tree}"]))
        assert blobs == {EMPTY_SHA1}, blobs
        assert len(trees) == 1, trees
        assert commits[0] != commits[1]
        return (f"independent repos, opposite intents: blob "
                f"{EMPTY_SHA1[:8]} and tree {list(trees)[0][:8]} identical; "
                f"commits {commits[0][:8]} != {commits[1][:8]} — pin "
                f"collision is not evidence of intended correlation")


def main():
    passed = 0
    for fn in CHECKS:
        detail = fn()
        print(f"PASS {fn.__name__}  — {detail}")
        passed += 1
    print(f"\nprobe: {passed}/{len(CHECKS)} PASS")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
