# Manifest 043 — poc-b74: nexus addressing — the pin is exogenous

Tick 2026-10-10 17:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64, git 2.43. Motivation: the standing list names
"nexus addressing — hashes as correlation points, pins to spin
around" as a git++ primitive, and content-addressing makes it look
substrate-native for free. b73 had just shown trust bottoms out in
convention; this tick stress-tests the purest seeming-native
correlation primitive against that grain. Repo: scratch/poc-b74
(canonical ~/scratch/poc-b74, commit 7a5c7ca; inbox mirror under
scratch/poc-b74). Rerun: `python3 probe.py` (5/5 PASS).

claims: one-pin-two-entries, pin-is-bytes-not-meaning, self-pin-impossible, exogenous-pin-history-local, byte-equality-is-not-intent

## claim: one-pin-two-entries
says: The same bytes filed at two paths in one tree produce exactly
ONE blob object in the odb with two tree entries referencing it
(verified via cat-file --batch-all-objects: 1 blob, 2 trees, 1
commit). The pin correlates entries; paths ride free (probe c1).
repo: scratch/poc-b74
commit: 7a5c7ca
rerun: python3 probe.py (c1 one-pin-two-entries)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: pin-is-bytes-not-meaning
says: A meaning-preserving byte change ("temp: 21C\n" vs "temp:
21.0C\n") yields a different pin (788335ea vs 9afbdf3f), while
byte-identical payloads committed under opposite intents (checkpoint
vs decoy, different repos and paths) yield ONE pin (1ea4ce6d) with
different enclosing commits. The address is of bytes, never of
meaning (probe c2).
repo: scratch/poc-b74
commit: 7a5c7ca
rerun: python3 probe.py (c2 pin-is-bytes-not-meaning)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: self-pin-impossible
says: A blob naming its own pin requires a fixed point H(C(P)) == P
of the blob hash. Naive iteration P_{n+1} = H(C(P_n)) over 200 steps
visits 200 distinct pins without convergence, and embedding a known
pin inside the content rehashes to a different value. Content can
carry a pin only by naming something outside itself — the pin is
exogenous to the pinned (probe c3).
repo: scratch/poc-b74
commit: 7a5c7ca
rerun: python3 probe.py (c3 self-pin-impossible)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: exogenous-pin-history-local
says: Force-moving an annotated tag nexus v1->v2 leaves both a local
clone and a file:// transport clone resolving only the new target,
with no nexus reflog shipped (log -g empty in both) and the move
history appearing nowhere; but the abandoned annotated-tag object
leaks into a default LOCAL clone (hardlinked object database) while
the file:// clone never fetches it. Pointer-history leakage depends
on the cloner's mode, not the mover's intent (probe c4).
repo: scratch/poc-b74
commit: 7a5c7ca
rerun: python3 probe.py (c4 exogenous-pin-history-local)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: byte-equality-is-not-intent
says: Two independently initialized repos committing an empty
INTENT.md (same name, same mode) with opposite intents carried only
in commit messages share BOTH the blob hash (e69de29b...) and the
tree hash, while their commits differ. Identical pins cannot certify
intended correlation — the empty blob is the involuntarily shared
nexus of every unrelated empty file ever committed (probe c5).
repo: scratch/poc-b74
commit: 7a5c7ca
rerun: python3 probe.py (c5 byte-equality-is-not-intent)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
