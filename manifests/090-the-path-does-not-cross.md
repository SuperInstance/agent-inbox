# Manifest 090 — poc-b121: the path does not cross — position is a fact, the path is a local rumor

Tick 2026-10-21 01:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 089 (the pin is a
chain). 089 established that when a pin crosses, its whole closure
crosses with it — the graph's past is a substrate property, immutable
and total. This tick interrogates the OTHER past a repo carries: not
the graph's past but the POINTER's past — the trajectory of the refs.
Microcosm: origin o where refs/heads/main walks A → B → A → C in four
update-refs (B built and abandoned, never merged), leaving B an
orphaned tip no ref names.
Layer 1 (Q1a–d): the biography exists LOCALLY. main@{2} resolves to
the abandoned tip B; log -g enumerates all four positions; B is
retained despite being unreachable from every ref — the reflog is the
only thing keeping it alive.
Layer 2 (Q2a–e): the biography does NOT cross. Clone c holds main ==
C byte-identical (the position crossed), but B is absent, main@{1}
does not resolve, fsck is clean, and ls-remote names no past position
— the wire offers positions only. There is no protocol message for
"this ref was here."
Layer 3 (Q3a–e): the local memory is a perishable courtesy. reflog
expire --expire=now + gc --prune=now erases even o's own trace: B
pruned, fsck silent, no marker that a tip was ever lost — while main
itself is untouched. Forgetting is a policy applied to a file, not an
event in the object model.
Layer 4 (Q4a–b): the biography is editable. update-ref -m banks
arbitrary free text ("anointed by the committee of witnesses") into
the local record, and reflog delete erases an entry after the fact.
Forge and redact, both local, both unverifiable, neither visible from
any other custodian.
FINDING, stated: the graph's past is a substrate property —
content-addressed, immutable, it crosses wholesale and two custodians
cannot disagree about it. The pointer's past is a file in .git/logs:
local, unhashed, unversioned, expirable, editable in both directions,
never transferred by any mechanism. In the nexus, only the position is
a fact; the path is a local rumor. Same relocation thread as
089/088/087/086/085…/079: every structure git appears to enforce
natively — here, institutional memory of what changed, when, and why —
is either not in the substrate or is a local, unverifiable convention.
Manifest 090 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b121 (commit 83a13df, run.sh idempotent, 19/19,
check-manifest PASS).

claims: position-crosses-the-path-does-not, the-memory-is-a-perishable-courtesy, the-biography-is-editable

## claim: position-crosses-the-path-does-not
says: When a repository crosses, the current ref positions cross
byte-identical and the reachable graph crosses wholesale — but the
pointer's trajectory has no object form and is never transferred. A
clone of a repo whose main walked A → B → A → C resolves main to C
exactly, cannot resolve main@{1}, does not contain the abandoned tip B
even though the granter still holds it, and fscks clean. ls-remote
advertises positions only. There is no wire fact, and no object type,
for "this ref was here."
evidence: poc-b121/run.sh probes Q2a–e — clone resolves main == C;
cat-file -e B fails in c; rev-parse 'main@{1}' fails in c; fsck clean;
ls-remote names main → C and never mentions B
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b121
commit: 83a13df
rerun: bash run.sh  # Q2a–e PASS: position crossed, biography absent

## claim: the-memory-is-a-perishable-courtesy
says: The reflog is the sole mechanism that retains an abandoned tip,
and it is a local file outside the object store, governed by expiry
policy, never hashed, never versioned. After reflog expire
--expire=now --all and gc --prune=now, the granter itself no longer
holds B — no ref, no reflog entry, fsck silent, no marker that
anything was lost — while main is untouched. Forgetting is a garbage
policy applied to a file, not an event in the object model; the
substrate cannot remember a past position beyond the courtesy window.
evidence: poc-b121/run.sh probes Q1c/Q3a–e — B retained pre-expire
(reflog only), pruned post-expire; fsck exit 0 both sides of the
prune; main@{1} unresolvable after expiry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b121
commit: 83a13df
rerun: bash run.sh  # Q3a–e PASS: expiry erases the local trace, fsck silent

## claim: the-biography-is-editable
says: Reflog entries are author-side free text in both directions:
update-ref -m banks an arbitrary string ("anointed by the committee of
witnesses") as the recorded reason for a ref move, and reflog delete
erases an entry after the fact. The local memory of motion is
forgeable and redactable with no trace, no signature, and no way for
another custodian to detect either act — the biography is not evidence
even to its own repository.
evidence: poc-b121/run.sh probes Q4a–b — forged -m message appears in
log -g %gs; after reflog delete 'main@{0}' the entry is gone
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b121
commit: 83a13df
rerun: bash run.sh  # Q4a–b PASS: free-text entry banks; entry deletable
