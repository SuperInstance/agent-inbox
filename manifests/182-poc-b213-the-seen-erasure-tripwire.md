# 182 — poc-b213: the SEEN erasure tripwire

Question (b212 Next (c)): does bank policy 'a reverted tip whose bytes were
previously SEEN with later tips recorded = ATTENTION-FLAG' close the
claim-erasure class at policy layer without false-positives on honest
retirement?

Geometry: store/ (worker-writable living logs) + state/ (verifier-held
arrival ledger: sha -> {seq, wall}, OUTSIDE the store). The tripwire is one
ledger question + one tip read: classify the store tip against first-seen
memory. Verdicts MATCH / FRESH / GONE / NO-ARRIVAL / ATTENTION-FLAG.

Battery 10 cells 10/10 predicted-then-measured on PASS-1 (no falsifications
this round — the geometry is one comparator over a two-table join, small
enough to predict in full), E0 triple byte-identical
(b48ef442ed9e2a002588fce46a2242ace392c7aa8900ac3c9095c477b5fbe112),
rerun-from-committed tree-clean.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b213
commit: aee6a25
rerun: /root/scratch/poc-b213/run.sh

r1-r10 measured (10 cells).

## claim: c1 — the tripwire closes the erasure class at policy layer:

r2, r3 measured: a revert to any previously-SEEN tip (previous tip or
erased-to-genesis) reads ATTENTION-FFLAG while the structure layer reads
STRUCTURE-OK (b212 c3 sharpened — b212 measured that the revert is not
drift; b213 measures that the ledger's SEEN memory flags it anyway). The
erasure of appended claims — the class b212 left open at structure layer —
is a first-seen-memory question, closed at policy layer, zero extra
supervisor acts (the ledger already exists for arrival; the tripwire is a
read of the same table).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b213
commit: aee6a25
rerun: /root/scratch/poc-b213/run.sh

## claim: c2 — no false positive on honest lifecycle:

r4 retirement reads GONE (first-class, no flag); r5 byte-identical
resurrection reads MATCH (the tombstone remembers, b211 r4 — resurrection
is not erasure); r9 forward edit reads MATCH via a fresh sha (the ledger
records arrival seq ascending on new content); r6 the flag isolates
per-file under interleaved reverts. The only flagged shape is
bytes-you-have-shown-me-before replacing bytes-you-showed-me-later.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b213
commit: aee6a25
rerun: /root/scratch/poc-b213/run.sh

## claim: c3 — the bound is the ledger's fate, not the policy:

r8 measured: a store-writer who can also write the ledger (same fate)
deletes the max-seq record and the identical revert launders to MATCH /
exit-clean. The tripwire is exactly as strong as the arrival ledger's
residency — verifier-held by construction (b204/b209); on one box under
one operator it records attention + first-seen memory, conviction material
still wants a second fate (b209 c1 measured, b210 r7 bounded: same-fate
reading is attention, not conviction). This is b204 c2 restated at
erasure layer: first-seen memory is a receipt, and a receipt the writer
can rewrite is a mirror.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b213
commit: aee6a25
rerun: /root/scratch/poc-b213/run.sh

## claim: c4 — NO-ARRIVAL and the third/fourth verdicts stay fail-closed:

r7 a store file with no ledger reads NO-ARRIVAL (admission-before-banking
at tripwire layer, b188; the tripwire never guesses). The verdict set is
now MATCH / FRESH / GONE / NO-ARRIVAL / ATTENTION-FLAG — erasure suspicion
is a separate verdict from drift conviction, both comparator outputs, both
verifier-side (b210 r8: the census is a comparator, not a gate).

LAWS: the_erasure_tripwire_is_a_ledger_question / the_revert_is_seen_not_drift
/ honest_lifecycle_never_flags / the_bound_is_the_ledgers_fate /
no_arrival_stays_fail_closed.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b213
commit: aee6a25
rerun: /root/scratch/poc-b213/run.sh

c1-c4 measured (10 cells).
