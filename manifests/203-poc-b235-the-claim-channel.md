# Manifest 203 — poc-b235: the claim channel

Tick 2026-10-24 17:15+08 (work through ~18:00+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: b234 Next (e) — the b-series
number-allocator race made mechanical. b234 claim 9 ("a name claim without atomic
compare-and-swap is advisory") begged the systematic question: WHAT makes a claim
atomic? Six allocators, two workers racing, exhaustive enumeration of every op
interleaving; A5 (git update-ref CAS) measured live on a fixture store.

## Method

Simulated POSIX-ish fs (each op atomic: mkdir soft/strict, O_CREAT|O_EXCL write,
mv; write-log for clobber evidence). Worker protocols as pure step machines:
A0 census-tail (b234 verbatim: ls -> max+1 -> mkdir(soft) -> overwrite write),
A0b census-strict no-retry, A1 mkdir-CAS with n+=1 retry, A2 O_EXCL with retry
(content bound AT claim instant), A3 pool-mv over a pre-provisioned pool with
EMPTY-POOL named, A4 content-hash name = sha1(body)[:8] (no census at all).
A5: live git update-ref refs/claims/poc-bNNN NEW OLD on a pinned-date fixture
store — read-and-claim folded into one store-atomic op. Predictions are
PREDICATES fixed BEFORE measurement (exact counts are the battery's job — b229
lesson); honest ledger PASS-1 -> PASS-2. Walls to out/run1.log; stdout
deterministic; E0 = three consecutive stdout-byte-identical runs. Scratch
superrepo commit 1e4e047.

## Results (law table, measured)

| alloc | runs | double-claim | clobber | learned | crashed |
|-------|-----:|-------------:|--------:|--------:|--------:|
| A0 census-tail | 70 | 36 | 36 | 0 | 0 |
| A0b census-strict | 58 | 0 | 0 | 0 | 24 |
| A1 mkdir-CAS | 384 | 0 | 0 | 252 | 0 |
| A2 o_excl | 94 | 0 | 0 | 60 | 0 |
| A3 pool-mv | 106 | 0 | 0 | 72 | 0 |
| A3 exhausted | 2 | 0 | 0 | 0 | 0 (empty_pool 2/2) |
| A4 content-hash | 6 | 0 | 0 | 0 | 0 |
| A4 same-body | 6 | 6 (agreement) | 0 | dedup 6 | 0 |
| A5 ref-CAS (live) | 2 racers | one ref | 0 | loser rc=128 | 0 |

Honest ledger: D1 pre-pass census-parser crash (int() on file paths — fixed, no
cell ran); prediction sharpening pre-measurement (learned==runs -> 0<learned<runs
for the serialized class); P1 (PASS-1, one probe-side root cause falsifying 4
cells): rec() appended parent worker locals at the both-done leaf and dropped
flags set in the done step's local (crashed/empty_pool/dedup/held) — physics
right, accounting lost. PASS-2 20/20 HIT, E0 triple byte-identical,
rerun-from-committed tree-clean.

claims: a0-silence, a0b-loud-not-safe, atomic-triplet, a4-content-identity, a5-ref-fold, deployment-verdict

## claim: a0-silence
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b235
commit: 1e4e047
rerun: /root/scratch/poc-b235/run.sh

A0 (b234's actual pattern: census -> mkdir(soft) -> overwrite write) over all 70
two-worker interleavings: 36 double-claims AND 36 clobbers, 0 learners. The
overlap class is half the space — the b234 collision was not bad luck, it is what
A0 always does. Last-writer-wins, first body unrecoverable, no error channel, no
receipt at the claim surface (b225 preservation law: nothing to detect afterward
either).

## claim: a0b-loud-not-safe
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b235
commit: 1e4e047
rerun: /root/scratch/poc-b235/run.sh

A0b (strict mkdir, NO retry): 24/58 runs end in the loser's crash, 0 clobbers,
0 double-claims — and 0 completed claims from the loser. Loudness without a retry
path is availability loss, not safety; detection that kills the detector's work
just moves the loss.

## claim: atomic-triplet
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b235
commit: 1e4e047
rerun: /root/scratch/poc-b235/run.sh

A1 mkdir-CAS (384 runs), A2 O_EXCL (94), A3 pool-mv (106): double-claim == 0 and
clobber == 0 across EVERY enumerated interleaving; learners == the overlap class
exactly (252/384, 60/94, 72/106); the serialized class completes untouched. The
census is still stale in all three — the window converts to a LEARNED retry
(EEXIST/ENOENT), never a silent clobber. A3's exhausted pool names EMPTY-POOL
2/2. The claim is only as strong as the primitive it rides; the retry loop is
what closes the census window.

## claim: a4-content-identity
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b235
commit: 1e4e047
rerun: /root/scratch/poc-b235/run.sh

A4 (name = sha1(body)[:8], no census): different bodies -> different names,
double-claim 0 over all interleavings, both workers always hold (no waiting).
Identical bodies -> "double-claim" reads as AGREEMENT (same name, same bytes),
dedup named 6/6 — idempotency, not contention. Sequential numbers are a
ledger-time projection movable to attestation without loss; the bank's manifest
sha256 convention already is content-addressing (b231 gauge law).

## claim: a5-ref-fold
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b235
commit: 1e4e047
rerun: /root/scratch/poc-b235/run.sh

Live git update-ref with old-value verify: two racers CAS refs/claims/poc-b001
from empty -> exactly one ref, loser rc=128 (asymmetric, observed). Stale CAS
(old=ZERO again after the ref exists) rejected rc=128 — no silent overwrite. Loser
re-census (fresh read of refs) -> claims poc-b002, refs grow to 2. update-ref
OLD NEW folds census-and-claim into ONE store-atomic op — the only tested
allocator with no TOCTOU window at all; the fs primitives all carry a window
closed only by the retry loop learning.

## claim: deployment-verdict
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b235
commit: 1e4e047
rerun: /root/scratch/poc-b235/run.sh

The bank's allocation channel is A0 verbatim (ls manifests|tail + mkdir + write),
with the ACCEPT round trip catching wounds after the fact. Cheapest correct fix
with zero new machinery: A2-style O_EXCL on the first claim file (manifest stub)
so the loser learns at claim time; the ledger stays as the receipt layer.
A5/update-ref is strongest but needs a git-write ceremony per claim — overkill at
tick cadence, right-sized if claim contention ever spans machines. Correctness
rule for any claim channel: every collision must be observed by the loser;
silent classes are the only failures that matter.

## Falsification

D1 pre-pass crash (census parser int() on nested file paths — pick_n now reads
directories only); fixed before any cell ran. Prediction sharpening
pre-measurement: A1/A2/A3 learners==runs -> 0<learned<runs (serialized class never
collides, never learns). P1 (PASS-1, one probe-side root cause, 4 cells): done
-worker flags lived in the done step's returned local; rec() appended parent
locals. Fixed by folding done-state locals; PASS-2 20/20, E0 3/3, tree-clean.

Next: (a) phase 2 supervisor ceremony (human-blocked, unchanged); (b) deployment
queue unchanged (c1-c5); (c) allocator fix from claim deployment-verdict is a
protocol proposal for Casey (O_EXCL first-claim stub) — proposal file or
deploy-only-with-Casey; (d) essay valleys: all named directive concepts + git-pp
legs + snap leg now have microcosms; further valleys open only from unread essays
(float-free, sparse-minds, the-collision-point, deliberate-asymmetry,
witness-marks, below-language, hook-phrases, ...) or deployment pressure.
