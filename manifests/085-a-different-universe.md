# Manifest 085 — poc-b116: a different universe — content address is placeless

Tick 2026-10-20 23:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thesis "a-different-universe": two repos built with zero
contact — different authors, emails, commit messages, no shared refs,
different commit timestamps. Layer 1 (Q1): the same bytes committed in
both universes produce the identical blob hash (df94b1f3...) — a
content address has no place in it; the object is the same object in
every universe that happens to hold those bytes. Layer 2 (Q2): `git
fetch ../B <raw-hash>` pulls B's tip into A by bare hash, with no
branch name, no shared ref namespace, no common history — universes
are joinable at any shared pin, and the pin is a hash, not a name.
Layer 3 (Q3): THE FINDING — after the import, `git fsck --strict`
exits 0 while printing a mere `dangling commit` notice for the foreign
tip. The foreign object is present in A's store, referenced by no ref
in A, and `git rev-list --all` still counts 1: A's history is
untouched. The object pool is universal; the universe is the refs.
"Dangling" is not an error — it is a reader-side notice that an object
is outside the current ref walk, and whether that matters is a policy
decision a renderer makes one layer up. Layer 4 (Q4): the foreign tip
checks out by bare hash into a detached HEAD and materializes byte-
identical content — reading needs no branch name, only the pin. This
is the nexus (083) seen from the other side: a hash is a correlation
point that works ACROSS universes, not just across projections inside
one. FINDING, stated: place is not a substrate property; identity is
content, reachability is refs, and a universe is a partition a reader
chooses to draw over a shared object pool. Same relocation as
084/083/082/081/080/079: every structure git appears to enforce
natively is a partition a renderer chose to draw.

Manifest 085 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b116 (commit 66aa7dd, run.sh idempotent, 5/5,
check-manifest PASS).

claims: content-address-is-placeless, universes-joinable-at-a-pin, the-universe-is-the-refs, reading-needs-only-the-pin

## claim: content-address-is-placeless
says: The same bytes committed in two wholly unrelated repos — different
authors, emails, messages, timestamps — yield the identical blob id.
A content address names bytes, not locations; the object is one object
wherever those bytes exist. Identity is not assigned per-universe.
evidence: poc-b116/run.sh probe Q1, A and B blob hashes equal (df94b1f3...)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b116
commit: 66aa7dd
rerun: bash run.sh  # Q1 PASS: identical bytes -> identical hash across universes

## claim: universes-joinable-at-a-pin
says: Two repos with no shared ref namespace and no common history can
be joined at any commit, addressed by bare hash. `git fetch <path>
<hash>` transfers the object subgraph without either side learning the
other's branch names. The join point is a content hash — correlation,
not naming.
evidence: poc-b116/run.sh probe Q2, A fetches B's tip by raw hash
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b116
commit: 66aa7dd
rerun: bash run.sh  # Q2 PASS: foreign tip present in A, fetched by bare hash

## claim: the-universe-is-the-refs
says: After importing B's tip, A's store holds a foreign commit that no
ref in A reaches; fsck exits 0 with only a dangling notice, and the
ref walk still counts A's single commit. The object pool is universal;
what partitions it into universes is the ref set. "Dangling" is a
reader-side notice, not a substrate verdict.
evidence: poc-b116/run.sh probe Q3, fsck rc=0 + dangling notice + rev-list count 1
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b116
commit: 66aa7dd
rerun: bash run.sh  # Q3 PASS: foreign object present, zero refs reach it, fsck clean

## claim: reading-needs-only-the-pin
says: Checking out the foreign commit in A by bare hash (detached HEAD)
materializes byte-identical content. No branch name, no remote-tracking
ref, no merge is required to read another universe — only the pin. Any
holder of the hash is a reader; read access is not gated by namespaces.
evidence: poc-b116/run.sh probe Q4, detached checkout of B's tip in A
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b116
commit: 66aa7dd
rerun: bash run.sh  # Q4 PASS: foreign commit materialized, bytes identical
