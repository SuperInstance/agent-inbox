# 181-poc-b212-the-standing-fleet.md

- task: poc-b212 — the standing fleet (b201 Next (c) / queue item (b) since b201, CLOSED)
- repo: /root/scratch
- path: poc-b212
- commit: 1a7eb2f
- rerun: bash /root/scratch/poc-b212/run.sh (cd /root/scratch/poc-b212; ~8 s; worker-writable store + supervisor-held fleet dir + verifier-held state, 34 verdict cells)
- expects: exit 0, "SUMMARY cells=34/34", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6

## claim: c1 — the append cadence is structure, not a vouch:
r1+r2 measured: provisioning verifies frozen doc (VERIFY) and living log
(STRUCTURE-OK) with genesis recorded as first contact, never truth (b204
c2 — arrival ledger NEW-HONEST both names, 5 fleet artifacts). Under the
real cadence (the log appends EVERY TICK) a tick append reads
STRUCTURE-OK, the fleet metadata is UNCHANGED by the append (no re-pin),
the arrival ledger records the new tip NEW-HONEST, and design A requires
ZERO supervisor mints for an honest append. An append is admitted by
construction; it is structure, never a content vouch.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b212
commit: 1a7eb2f
rerun: /root/scratch/poc-b212/run.sh

r1, r2 measured (10 cells).

## claim: c2 — the frozen doc's honest edit costs exactly one ceremony:
r3 measured: a prose edit to the frozen standing doc convicts at the PIN
leg (CONVICT-PIN); the repair round trip is exactly one ceremony — the pin
file and the sig file re-minted, nothing else in the fleet changes
([pins/...sha256, sigs/...sig] measured byte-diff), and the ledger records
the new tip NEW-HONEST. The honest-edit cost of a frozen file is a
bounded, countable writer-set act (b202 r6 at fleet layer).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b212
commit: 1a7eb2f
rerun: /root/scratch/poc-b212/run.sh

r3 measured (4 cells).

## claim: c3 — truncation classes: the revert is not drift:
r4 measured: cutting INSIDE the genesis bytes convicts at the prefix leg
with the first-divergence byte localized (CONVICT-PREFIX@40); but
truncating the APPENDS back to genesis reads STRUCTURE-OK — the revert
rides retirement semantics (b210 r4: byte-identical resurrection MATCHes;
erasing appended claims is structure-invisible), and only the verifier-held
arrival ledger remembers (SEEN). First-seen memory admits byte-identical
reverts as honestly as it admits honest retirement; the erasure of claims
is attention-and-attestation material, never structure material.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b212
commit: 1a7eb2f
rerun: /root/scratch/poc-b212/run.sh

r4 measured (3 cells).

## claim: c4 — the anchor's domain ends at the anchor:
r5 measured: an edit INSIDE genesis convicts at the exact edited byte
(CONVICT-PREFIX@51 — first CHANGED byte, not phrase start; PASS-1's
arithmetic error corrected); an edit INSIDE appended content reads
STRUCTURE-OK. The prefix leg anchors only the genesis bytes — everything
past the anchor is admitted by construction. r6 measured the content
consequence: an appended lie reads STRUCTURE-OK under design A (structure
cannot convict content, b186); design B (signed append) convicts a
worker-key tipsig at the SIG leg but requires a supervisor mint per tick —
infeasible at cron cadence for a log the worker writes by construction
(b199 r5 same-writer bound). Meaning in the tail rides the arrival ledger
(attention) and attestation, never the structure legs.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b212
commit: 1a7eb2f
rerun: /root/scratch/poc-b212/run.sh

r5, r6 measured (6 cells).

## claim: c5 — the window is key-free grammar; the date rides the signature:
r7 measured: a back-dated re-mint fires the WINDOW leg first, and the
window convicts with NO key material (CONVICT-WINDOW under pubkey=None —
grammar-before-keys, b202 r2 at fleet layer, for both the frozen doc and
the living log). The honest forward-date repair is LOUD until every
dependent sig re-mints: with dates moved to D1 the stale anchor sig
(minted over D0) fires CONVICT-SIG before any content leg — the fleet
date is part of the signed payload, so moving a date without re-minting
its sigs convicts in-band (b202 r6 restated: the honest round trip is one
re-pin ceremony per touched file, pin+sig+anchor-sig). Post-ceremony both
files VERIFY / STRUCTURE-OK.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b212
commit: 1a7eb2f
rerun: /root/scratch/poc-b212/run.sh

r7 measured (7 cells).

## claim: c6 — the portable reader and the economics:
r8 measured: a reader holding only the supervisor pubkey (no verifier
state) verifies the frozen doc (VERIFY) and the living log structure
(STRUCTURE-OK, the appended lie included — the reader sees structure, not
meaning); the arrival ledger is absent from the fleet dir (NO-ARRIVAL) —
first-seen memory is verifier-side, distribution is the fleet's new job
(b200). r9 measured the economics: living-verify 0.394 ms/tick vs the
byte-pin counterfactual 1.513 ms/tick (~3.8x, a re-pin ceremony per tick
avoided), full fleet verify 1.07 ms, live standing census 32 files / 2
log-class as COST-only (b203 PASS-2 lesson). The per-tick fleet habit is
affordable; the scarce layer remains the writer set, not the compute
(b199 r7).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b212
commit: 1a7eb2f
rerun: /root/scratch/poc-b212/run.sh

r8, r9 measured (4 cells; wall-times as COST lines, excluded from E0).
