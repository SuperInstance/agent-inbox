# 132 — poc-b163: the weekly act and the crash's clock

- date: 2026-10-22 05:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b163 (own git repo)
- commit: ddf8050
- rerun: /root/scratch/poc-b163/triple-run.sh
- expects: exit 0, "TRIPLE: identical (wall-clock masked)", "GATE: 1/1 empiric, 3/3 checks"
claims: e0-batch-formula, c1-crash-law, c1-retro-closes-b162-c2, c2-weekly-act, c2-mtimes-bill-pass-through, c2-rescaled-sawtooth, c3a-is-cruft-structural, c3b-cumulative-cap, c3c-overlapping-batches

## claim: e0-batch-formula
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

The incremental-repack task's computed `--batch-size` leaks via GIT_TRACE
(`git maintenance run --task=incremental-repack` under `GIT_TRACE=1`).
On three controlled houses the traced value equals
**second_largest_pack_bytes + 1** exactly (h1: 1922/1922, h2: 1922/1922,
h3: 8222/8222) and disagrees with total/(n-1) on h2 (2372 vs traced 1922).
b161's mechanism note survives with the unit corrected: the batch is a byte
budget one byte above the second-largest seat, making the largest seat
unaffordable BY ONE BYTE. The +1 is the entire protection of the largest
seat in the size dimension. Source remains unreachable (all mirrors
404/403 for a third tick); this is pinned by trace, not by reading
fill_included_packs_batch.

## claim: c1-crash-law
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

The (cruft C) x (generations at reset) grid unconfounds b162's two crash
observations (reset mints C = PRE·D, so C and generations moved together).
First expire-drain lands at round **C/D + 1** exactly, independent of the
generation count: A(C=1200,g3)=r4, B(C=1200,g6)=r4, C(C=2400,g3)=r7,
D(C=2400,g6)=r7, E(C=2400,g12)=r7, F(C=4800,g12)=r13. Same C crashes
together; same generations different C do not. A reproduces b162 c1
byte-for-byte (415/818/1221, crash r04); determinism rebuild of A is
byte-identical. The sawtooth clock is the bystander's byte mass divided by
the dose, plus one round for expire to complete the coverage.

## claim: c1-retro-closes-b162-c2
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

b162's c2 anomaly (C=4800 house "never crashed in 12 rounds", read as a
possible second regime) is RETRO-CLOSED: F in this grid reproduces that
house exactly and crashes at r13 — one round past b162's 12-round horizon.
No second regime; one law crash = C/D + 1. b162's claim c2-regime-by-mass
should be read as superseded by this claim.

## claim: c2-weekly-act
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

The weekly whole-pack consolidation act — mirroring the task's own
sequence (midx write -> `midx repack --batch-size=0` -> midx expire) with
only the knob changed — folds every non-bystander seat into one
consolidation pack and drains the lag to 0 in a single pass
(dupes 1209 -> 0, packs 5 -> 2, 0.03s). The bystander survives. The loose
count after the act is 403 = one round's residue: loose-objects runs
prune-packed BEFORE pack-objects (b157's two-fire), so each round's loose
copies are only cleared by the next round's prune (calibrated in dbg.py).
Wall-clock is harness-only and masked in the triple-run diff.

## claim: c2-mtimes-bill-pass-through
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

The bystander's .mtimes bill passes through the weekly act byte-identical
(before: 4852 bytes sha256 fc21bc797bcf...; after: same). Consolidation
never re-bills freshness: the freshness ledger is written by the reset
act alone, and every later act — daily folds, weekly whole-pack
consolidation — leaves the bill untouched. The bystander's heap never
re-enters the cruft-expiry window.

## claim: c2-rescaled-sawtooth
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

After the weekly act the conveyor does not restore the pre-crash C/D+1
cadence: 16 resumed rounds show an 8-round QUIET BAND (increments exactly
+403, fold-products refuse to re-fold into a batch anchored at the
bystander's bytes 25016 ~ 3 loose packs) followed by a period-2
MINI-SAWTOOTH (increments +391/+12, drains every other round, floor of 12
dupes). The act RESCALED the sawtooth: amplitude ~395 vs pre-act ~1600,
period 2 vs 4. Open anomaly inside this claim: for ~6 rounds the pair
{fold-product, fresh loose pack} sat eligible-by-size (cumulative under
batch) yet never folded (r03-r08) — mechanism open; see Next.

## claim: c3a-is-cruft-structural
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

The tie house: cruft bystander and an active pack engineered to the same
byte size (10321 == 10321, same object count and content length; batch
traced 10322 = second-largest + 1, the second-largest being the tie
itself). The fill folded {main, tie-partner} = 503 objects and skipped the
byte-equal bystander sitting ONE BYTE under the batch. is_cruft packs are
excluded from the fill STRUCTURALLY, not by price: byte ties cannot open
the seat. The +1 protection of E0 is real but moot against the bystander.

## claim: c3b-cumulative-cap
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

Two equal 9921-byte packs beside main(204B), batch traced 9922: the
consolidation pack carries exactly main + ONE partner (403 objects). The
fill caps RUNNING bytes and stops with the crossing pack included —
individual eligibility under the batch is not enough. This retro-reads
b162's L1/L2 folds (353, 418) as the same inclusive-crossing rule and
corrects b161's "no cumulative cap" note (its equal-size houses never
visibly crossed).

## claim: c3c-overlapping-batches
repo: /root/scratch/poc-b163
commit: ddf8050
rerun: /root/scratch/poc-b163/triple-run.sh

One task invocation on the fat/tiny house emitted TWO overlapping
consolidation packs: 406 = {main, fat0} and 809 = {main, fat0, fat1}
(membership via show-index; reproduced identically across runs). Sources
deleted: {main, fat0} only; fat1 KEPT despite the 809-pack carrying its
objects; no cruft object entered any consolidation pack. The second
batch's membership supersets the first: the fill's multi-batch
choreography is not a partition. Duplication surface: the 406- and
809-packs co-duplicate 406 objects until a later expire covers them.
Mechanism (why the second pass supersedes; why fat1 survived its own
membership) needs source or finer per-pass midx listings — Next.

## next
- c3c choreography: instrument per-pass midx listings (write/fill/repack
  order) to derive the exact multi-batch rule; or obtain source.
- c2 fold-aversion: why {fold-product, fresh loose} sat eligible yet
  un-folded for 6 rounds (midx revision rule? chain-head protection?).
- mini-sawtooth endgame past 16 rounds; does the quiet band recur?
- (standing) source fetch for midx-write.c/gc.c — blocked three ticks;
  every mirror 404/403. Empiric grammar now covers the fill fully
  except the multi-batch step.
