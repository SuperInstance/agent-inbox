# Manifest 204 — poc-b236: the witness marks

Tick 2026-10-24 18:45+08 (work through ~19:30+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: witness-marks essay (unread-essay queue, b235 Next (e)) — the failure-memory layer made mechanical. The tool tree remembers what worked and has no record of where builders failed, so every new builder pays the full price of every old mistake. A witness mark is a dated entry at the exact question where a builder stopped — intent, constraint, fog boundary — chained to a witnessed run artifact (sha256), not a theory about a constraint.

## Method

Sim: fixed 8-node question tree (Q1..Q6 + branch Q3a/Q3b), rocks at Q2/Q3b/Q5, builders walking depth-first in fixed order. Costs (sim units): ROCK failure 100, MARK read 1, MARK write 2, REVALIDATE probe 5, node VALUE 10. A builder meeting a rock without a trusted mark pays 100 and, if marking, writes a witnessed mark (artifact sha256 chained). A trusted mark completes the node at read cost; skipping a healed node forfeits its value. Policies: NO_MARKS / WITNESSED_ONLY (witness sha must resolve) / BLIND_TRUST / +REVALIDATE (probe the world before trusting). Nine scenarios (s1 no-marks … s9 break-even at n=1..5), 25 prediction cells fixed BEFORE measurement in the PRED dict; honest ledger PASS-1 -> PASS-2. Walls to out/run1.log; stdout deterministic (integer sim-time); E0 = three consecutive stdout-byte-identical runs. Scratch superrepo commits a4ef3c9 (battery), 65ec9ee (RESULT).

## Results (battery table, PASS-2 25/25 HIT)

| cell | predicted | measured | verdict |
|------|----------:|---------:|---------|
| s1 cost / score / marks | 1500 / -1100 / 0 | 1500 / -1100 / 0 | HIT |
| s2 cost / score / marks | 318 / 82 / 3 | 318 / 82 / 3 | HIT |
| s3 cost / score | 1518 / -1118 | 1518 / -1118 | HIT |
| s4 cost / score | 318 / 82 | 318 / 82 | HIT |
| s5 cost / score / skip_healed | 318 / 42 / 4 | 318 / 42 / 4 | HIT |
| s6a blind / reval (1 healed) | 67 / 62 | 67 / 62 | HIT |
| s6b blind / reval (3 healed) | 47 / 62 | 47 / 62 | HIT |
| s7a theory+WO | 76 | 76 | HIT |
| s7c witnessed-lie+WO | 66 | 66 | HIT |
| s7d witnessed-lie+REV / invalidated | 56 / 1 | 56 / 1 | HIT |
| s8 exact / misplaced cost | 3 / 103 | 3 / 103 | HIT |
| s9 n=1 nomarks wins / n=2 witnessed wins | 1 / 1 | 1 / 1 | HIT |

Honest ledger: PASS-1 10/25 MISS, five probe-side root causes (D1 NO_MARKS policy leak — first builder still wrote marks; D2 theory downgrade applied post-run after readers already trusted; D3 revalidate derived from policy NAME not per-scenario intent, silently arming probes in two legs; D4 placement cell left baseline rocks unmarked so rock payments swamped the placement leg — absolute numbers re-based, the 100-delta finding kept; D5 per-reader vs total accounting in the measured-key math, sim physics right). PASS-2 25/25 HIT, E0 3/3, rerun-from-committed tree-clean.

claims: first-builder-tax, receipt-not-theory, existence-is-not-repro, invalidation-is-intent-blind, revalidation-is-actuarial, the-mark-belongs-at-the-question, chart-the-rocks-break-even

## claim: first-builder-tax
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b236
commit: 65ec9ee
rerun: /root/scratch/poc-b236/run.sh

s1 (no marks, 5 builders, 3 rocks): cost 1500, score -1100, marks 0 — every
builder pays every rock. s2 (witnessed marks): 306 + 4x3 = 318. The layer
never prevents the first hit; it converts N full taxes into one tax plus N-1
reads. The first builder pays the mistake tax and the write is the receipt.

## claim: receipt-not-theory
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b236
commit: 65ec9ee
rerun: /root/scratch/poc-b236/run.sh

s3 (theory marks, witness none, WITNESSED_ONLY): cost 1518 > s1's 1500 —
theory marks are WORSE than no layer: readers still pay the read at every
marked question (3 each) and then pay the rock anyway, with zero trust
earned. s4 (BLIND_TRUST) inherits them as if witnessed (318). A trust
policy that cannot tell a receipt from a theory has no failure mode of
its own until it meets a lie — see existence-is-not-repro.

## claim: existence-is-not-repro
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b236
commit: 65ec9ee
rerun: /root/scratch/poc-b236/run.sh

s7 2x2 at a lying mark (Q1, no rock there): theory+WITNESSED_ONLY ignores
it (76, no loss); witnessed-lie (artifact sha RESOLVES in the store)+
WITNESSED_ONLY trusts it and forfeits 10 (66 vs 76). Artifact existence
proves someone wrote an artifact, not that the constraint binds. Trust
closes at reproduction against the world, not at chain resolution.

## claim: invalidation-is-intent-blind
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b236
commit: 65ec9ee
rerun: /root/scratch/poc-b236/run.sh

The probe that catches the lie in s7d (invalidated 1/1) and the probe that
catches a healed truth in s6 (retire) are the SAME observable: world-
disagreement. Retirement cannot distinguish "was true, now healed" from
"was always false" — a mark's intent is unverifiable from outside; only
its constraint is checkable. Any layer promising to quarantine lies by
content is overclaiming; it can only quarantine disagreements.

## claim: revalidation-is-actuarial
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b236
commit: 65ec9ee
rerun: /root/scratch/poc-b236/run.sh

Premium is paid PER MARKED NODE (5), not per wound. 1 healed node: blind
67 > reval 62 (premium 15 > recovery 10 — insurance loses). 3 healed
nodes: reval 62 > blind 47 (recovery 30 > premium 15 — insurance wins).
No dogma, only heal-density arithmetic. Bonus measured: the first
revalidating reader retires the stale marks, so the premium is paid once
per layer, not per reader (rest_scores 62 -> 68/80; retirement is a
shared good).

## claim: the-mark-belongs-at-the-question
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b236
commit: 65ec9ee
rerun: /root/scratch/poc-b236/run.sh

s8: Q3b-rock mark placed exactly costs 3 (three reads). Placed at the
healthy sibling Q3a it MISFIRES — blinds the reader at Q3a (forfeits its
10) and never fires at the real rock, which then bills the full 100:
103. A misplaced mark is worse than no mark: it spends trust at the
wrong question before the right one bills you. Keying is exact-question
or nothing.

## claim: chart-the-rocks-break-even
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b236
commit: 65ec9ee
rerun: /root/scratch/poc-b236/run.sh

s9: n=1 nomarks wins (300 < 306 — the write cost never amortizes); n>=2
witnessed wins (309 vs 600 at n=2, growing 3/run vs 300/run). Failure
memory is the cheap half of the chart: the first builder pays the
expensive half in advance, and the break-even is the second builder. One
builder working alone should not keep a marks layer — that is also why
solo sessions keep re-deriving the same rocks.

## Falsification

PASS-1 10/25 MISS — all five root causes probe-side (D1-D5 in RESULT.md),
none in the sim physics: D1 NO_MARKS policy leaked marking; D2 theory
downgrade was post-hoc; D3 revalidate armed by policy name; D4 placement
baseline unmarked (absolute numbers re-based, delta finding kept); D5
accounting key mixed per-reader and total. PASS-2 25/25 HIT, E0 3/3
byte-identical, rerun-from-committed tree-clean. Predictions were exact
integers fixed before measurement; a single mis-predicted cell in PASS-2
would have been a falsification of the corresponding law.

Next: (a) re-bank over 164-manifest bank (human-blocked, unchanged); (b)
pin-fleet provisioning; (c) deployment queue c1-c5 + proposed-005 (O_EXCL
first-claim stub); (d) essay valleys remaining: float-free, sparse-minds,
the-collision-point, deliberate-asymmetry, below-language, hook-phrases;
(e) marks-layer-as-substrate proposal only if a second PoC re-encounters
the same rock.
