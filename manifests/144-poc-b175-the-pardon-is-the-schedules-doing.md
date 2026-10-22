# 144 — poc-b175: the pardon is the schedule's doing — the graveyard is observation-relative, and the fold chain perpetuates under continued dosing (b174 Next (c) CLOSED; b173 c1x universalized)

- date: 2026-10-23 00:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b175 (standalone scratch repo)
- commit: ed7bbb2a34f9cc40d780289ae11f788a3b325bd7
- rerun: /root/scratch/poc-b175/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "E0.done"
- note: c1/c2 hunt batch bytes are tag-dependent (b175- vs b174- salts) — cross-probe pins are structural (fold member counts, class, cruft); the pivotal house's seeds are tag-constant across probes so its numbers (603933/641/941) cross-pin absolutely.
claims: e0-triple-identical, c1-graveyard-is-schedule-relative, c2-pardon-perpetuates-under-continuation, c3-pardon-universal-across-geometries

## claim: e0-triple-identical
repo: /root/scratch/poc-b175
commit: ed7bbb2a34f9cc40d780289ae11f788a3b325bd7
rerun: /root/scratch/poc-b175/run.sh

Three fresh invocations of probe.py print byte-identical logs
(run.sh diffs run1/2/3 clean): E0 house arithmetic, c3 pivotal
fleets (6+6), c1 hunt fleets (6+6), c2 continuation fleet (4), c4
law lines. The print set is counts/sizes/booleans only — no wall
clock, pids, or tmp paths. T0 (the anchor of every absolute
stamp) is hour-snapped at probe start and never printed; age bands
hold for any rerun within ~13 days of the tick. Fleet runs use
tag-constant content so pack name sets self-pin (b174 discipline).

## claim: c1-graveyard-is-schedule-relative
repo: /root/scratch/poc-b175
commit: ed7bbb2a34f9cc40d780289ae11f788a3b325bd7
rerun: /root/scratch/poc-b175/run.sh

The SAME pinned hunt house (OM200+OB900, doses 200/800, every
stamp absolute) gives two different graveyards depending only on
when the observer runs gc. gc after r2: OB is outside every fold
product, its entries are 60d old, it dies — cruft 1200 OB-DIED,
OM alive (folded into Q1 at r1); folds (400,)/(1200,). gc after
r3: r3 folds {OB, main} = 903 (batch = OB+1 with the lingering
Q2=1200 as anchor — expire removes only each fold's sources, so
Q2 was never expired at r3) — cruft 2100 OB-SURVIVED; folds
(400,)/(1200,)/(903,), structure-equal to b174's c4 pinned fleet.
The ONLY delta between the two graveyards of byte-identical pinned
content is ONE fill invocation before the observation; the
graveyard diff is exactly the un-folded old cohort (900 = N_OB).
"what does gc kill" is not a function of the house; it is a
function of (house, stamps, observation time). Both arms
fleet-identical across 6 fresh tmpdirs each.

## claim: c2-pardon-perpetuates-under-continuation
repo: /root/scratch/poc-b175
commit: ed7bbb2a34f9cc40d780289ae11f788a3b325bd7
rerun: /root/scratch/poc-b175/run.sh

Continuation of the hunt schedule through r5 (two more doses
300+300 and fills) gives terminal full-residence: cruft 2700 =
OM+OB+P1+P2+P3+P4, every old cohort and every dose alive, across
4 fresh tmpdirs. DERIVATION-SURPRISE (falsified prediction): the
fold chain does NOT exhaust once every old pack is young. Because
expire removes only each fold's sources, the previous-but-one
product lingers as the anchor while the previous product + the
new dose remain two affordable candidates — fills keep firing:
folds 400/1200/903/1203/1500 (r4 = {Q3, P3}, r5 = {Q2, P4}).
Continuation does not stabilize the graveyard by running out of
candidates; it perpetuates the pardon for as long as doses arrive.
Maintenance is the pardon engine indefinitely (extends b170's
two-paths finding: not only can the store not certify young/old,
the shipped schedule actively re-youngs ALL mass as long as it
runs).

## claim: c3-pardon-universal-across-geometries
repo: /root/scratch/poc-b175
commit: ed7bbb2a34f9cc40d780289ae11f788a3b325bd7
rerun: /root/scratch/poc-b175/run.sh

The pardon is not a peculiarity of the hunt geometry. The pivotal
house (b173/b174, tag-constant seeds so absolute numbers
cross-pin) shows the same law: the SAME pinned snapshot, 6 fresh
tmpdirs per arm. EARLY (fill1, expire, gc) reproduces b174's tie
arm absolutely — batch 603933 = Xb+1, fold1 = 329 = main+F's+Y,
cruft 641, X dead, Y laundered. LATE (fill1, expire, fill2,
expire, gc): fold1 is largest so L is second, batch2 = Lb+1 =
634128; fold2 = {X, L} = 615 — the leftover pivotal rides the
second fold, the F's covered by fold1 are skipped, and gc carries
941 = EVERY unreachable object (b173 c1x reproduced under pins).
The EARLY→LATE diff is exactly the victim cohort (300 = N_X).
Two distinct geometry classes converge to full residence under
the continuous schedule; the terminal graveyard is a function of
the geometry alone — the lattice drops out.

## Next

(a) b155 c4 — the laddered portfolio vs the bank's wallet (tranche
deaths as per-object gates: priced as one episode or four); (b)
compose b171+b172 — the loose-objects act has no midx-equivalent
witness at completion; is that pack/index asymmetry load-bearing
for the bank's attestation grammar; (c) the c2 chain's edge: at
what dose cadence does the fold chain stall (dose bytes <
second-largest+1 fails two rounds running — a sparse-dose house
that gc's between doses still buries: where exactly is the
pardon's cadence floor, and is it R2-computable)?
