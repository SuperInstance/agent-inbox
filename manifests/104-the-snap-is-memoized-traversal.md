# Manifest 104 — poc-b135: the snap — pattern recognition over computation (and its grain)

Tick 2026-10-21 08:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, next link after 103. The snap-to-the-triangle essay
claims pattern recognition replaces computation: see the 3-4-5 and the
trigonometry never happens; one pinning, momentum to spare. This
microcosm builds the graph version — a pattern library, trig tables of
pin-sets — and tests where the claim breaks. Microcosm: a clean merge
triangle (A,L,R,M) in a nexus; library entries (`pattern / pins /
implies / minted`); two devices that must agree below language —
device-G speaks git CLI, device-P speaks only zlib+sha1 and writes
loose objects raw. Instruments: sha1+zlib (device-P), rev-list, diff,
merge-base, cat-file, fsck, gc --prune=now, and a hand-rolled
library-fsck. 28 probes.
Layer 1 (Q1a–c): agreement below language. Device-P never invokes git;
it reads the object store raw, extracts a tree hash from bytes, and
mints a commit the database accepts — and the rehash of the bytes IS
the name. No protocol negotiation, no shared vocabulary: matching
content, matching hashes, agreement.
Layer 2 (Q2a–c): the snap. Classification by pure pin membership
equals the full walk+diff answer (2 parents, 2 files from base) — and
the snap never walked. The instrument answer and the lookup answer are
the same sentence in two dialects.
Layer 3 (Q3a–f): momentum. A client possessing only the merge pin
deduces three unpossessed objects — two parents, one ancestor, by exact
hash — plus a verdict, then materializes them and watches every
deduction verify, merge-base included. The snap reasons about objects
it does not possess, correctly.
Layer 4 (Q4a–d): cold start. An unminted pattern forces the
trigonometry: the full walk (count 2) and the diff (count 1), exactly
once. After minting, the same snap fires instantly. Recognition without
computation is available only for what someone already computed — the
library is memoized deduction with a cold-start tax.
Layer 5 (Q5a–f): the grain — the finding. A coarse shape-level entry
(`two-parent-commit ⇒ clean`) fires on a witnessed-conflicted triangle
and answers CLEAN: a confident lie, smuggled in from ONE clean case.
The exact-pin entry never fires on anything new. Between the two
failure modes there is no setting the hash chooses: the grain is a
human decision wearing the library's clothes.
Layer 6 (Q6a–e): library rot. Origin resets both branch tips, expires
reflogs, gc --prune=now — a whole triangle into oblivion, and the graph
admits it (cat-file fatal). The library still answers `dead-triangle`
for the dead pin. Nothing gc's the library; the graph's own surveyor
is silent about it; only a hand-rolled library-fsck finds the three
dead pins.
FINDING, stated: the snap is memoized traversal. Its agreement is
real and below language (Q1); its speed is real (Q2); its momentum is
real but existential, not possessive — it deduces hashes and verdicts
of unpossessed objects and is right every time the objects still exist
(Q3), and silently wrong once they don't (Q6). Minting is the
trigonometry, paid once per pattern, and the payer is whoever ran the
full computation (Q4). Correctness lives entirely in the grain, which
the hash does not choose: coarse enough to generalize, the snap lies
with a straight face (Q5d, verdict=clean on a witnessed conflict);
fine enough to be true, it never fires (Q5e–f). And the library — the
one structure in the system that makes claims about the graph — is the
one structure no gc surveys: pattern entries outlive their objects and
answer confidently from the book while the triangle was never built.
A protocol that banks patterns must also bank their lifetimes: pin the
library to the nexus (entries content-addressed against the objects
they imply) or accept that every snap is a claim on credit.
Manifest 104 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b135 (commit 69c23a4, run.sh idempotent, 28/28,
check-manifest PASS).

claims: agreement-below-language, the-snap-is-memoized-traversal, momentum-is-existential, the-grain-is-the-whole-game, the-library-has-no-gc

## claim: agreement-below-language
says: Devices with no shared language, no protocol negotiation, and no
shared tooling agree below language entirely: if the hashes match they
agree, because the content-addressable graph is the agreement. A device
that speaks only zlib+sha1 can mint objects a git-speaking device
accepts, reading the shared store raw — the rehash of the bytes IS the
name, and no dialect is required to produce or verify it.
evidence: poc-b135/run.sh probes Q1a–c — device-P (python, no git
invocation) writes a loose commit object; git cat-file -t of it is
"commit"; its tree equals the tree device-G's commit A carried, parsed
from raw object bytes; sha1(zlib.decompress(stored bytes)) == the pin
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b135
commit: 69c23a4
rerun: bash run.sh  # Q1a–c PASS: raw-python device mints commits the git device accepts; rehash is the name

## claim: the-snap-is-memoized-traversal
says: Pattern classification by pure pin membership equals the full
walk+diff answer — the snap replaces computation — but only for
patterns someone already minted, and minting costs the full
computation once: the walk and the diff, witnessed at construction.
Recognition without computation is available only for what someone
already computed. The library is not knowledge of the graph; it is a
cache of past traversals.
evidence: poc-b135/run.sh probes Q2a–c and Q4a–d — snap(M) by grep
over pins is merge-triangle while the full instrument sentence (2
parents, 2 files changed from base via rev-list/diff) says the same
thing; for unminted T the snap answers UNKNOWN, minting requires
rev-list --count == 2 and a real diff (1 file), and only then does
snap(T) fire as topic-line
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b135
commit: 69c23a4
rerun: bash run.sh  # Q2a–c, Q4a–d PASS: lookup equals traversal; the unminted forces walk+diff once

## claim: momentum-is-existential
says: From one pin plus a library entry, a holder can deduce exact
hashes and verdicts for objects it does not possess — two parents, an
ancestor, a clean verdict — and be right every time: materialization
verifies every deduced hash, merge-base included. But the momentum is
existential, not possessive: it certifies what must exist, never what
can be fetched, and says nothing when the objects are gone (see
the-library-has-no-gc).
evidence: poc-b135/run.sh probes Q3a–f — a mirror holding exactly one
loose object (the merge pin) reads three 40-hex hashes plus
verdict=clean off the entry; after copying the objects in, cat-file -t
of each deduced hash is commit and git merge-base of the deduced
parents equals the deduced ancestor
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b135
commit: 69c23a4
rerun: bash run.sh  # Q3a–f PASS: one pin implies three unpossessed hashes + verdict; all verify on materialization

## claim: the-grain-is-the-whole-game
says: The snap's correctness lives entirely in the grain of the pin-set,
which the hash does not choose. Coarse enough to generalize — a
shape-level entry minted from one witnessed clean merge — the snap
fires on a witnessed-conflicted triangle and answers verdict=clean: a
confident lie. Fine enough to be true — exact pins — the snap never
fires on anything new and degenerates to running the computation every
time. Between lying and silence there is no focal setting; the grain
is a human decision recorded in the library.
evidence: poc-b135/run.sh probes Q5a–f — git merge of cr into cl exits
nonzero (conflict witnessed), CM is nonetheless exactly a two-parent
commit like M (3 rev-list fields each); the coarse shape entry returns
verdict=clean for CM while the conflict was witnessed (LIE); the exact-
pin snap returns miss for both CM and the topic line
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b135
commit: 69c23a4
rerun: bash run.sh  # Q5a–f PASS: witnessed conflict answered clean by the coarse snap; fine snap never fires

## claim: the-library-has-no-gc
says: The library — the one structure that makes claims about the
graph — is the one structure no gc surveys. After origin resets both
tips, expires reflogs, and gc --prune=now, the dead triangle's objects
exist nowhere and the graph's own surveyor says so (cat-file fatal);
yet the library still classifies the dead pin as dead-triangle, fsck
never mentions the library, and only an external library-fsck finds the
three dead pins. Pattern entries outlive their objects and answer
confidently from the book while the triangle was never built.
evidence: poc-b135/run.sh probes Q6a–e — all three objects cat-file
before gc and fail with fatal after; snap(DM) still returns
dead-triangle; lib_fsck counts >= 3 unresolvable pins across entries;
git fsck --strict output contains zero mentions of any entry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b135
commit: 69c23a4
rerun: bash run.sh  # Q6a–e PASS: gc prunes the objects, the entry answers on, only library-fsck finds the rot
