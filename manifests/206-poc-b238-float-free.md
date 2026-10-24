# Manifest 206 — poc-b238: float free

Tick 2026-10-24 20:45+08 (work through ~21:05+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: float-free essay (unread-essay queue, b237 Next (d)) — the attention tax made mechanical: the cost of a rope is not its failure probability but its TENDING. DOCK(K, vendor?): K ropes, round-robin tending under attention budget A, a tend covers 2 epochs (rot dynamics), capacity floor(12*up/K), vendor levy with lapse=cap-0 and reinstatement fee. FLOAT: 2 ropes, flat 3/epoch, all state versioned party-side. Six scenarios, 38 exact-integer prediction cells fixed BEFORE measurement in the PRED dict.

## Method

Pure deterministic sim (no fixture store needed; no git-dependent cells). Walls to out/run1.log only; stdout = battery table. E0 = three consecutive stdout-byte-identical runs (ae5813f8f47cb58e...). Scratch superrepo commit 6214730 (probe.py + RESULT.md + run.sh + .gitignore; out/ gitignored — probe rebuilds deterministically).

## Results (PASS-1 38/38 HIT, ZERO falsifications)

| scenario | predicted | measured | verdict |
|----------|----------:|---------:|---------|
| s1 all-up A=8: dock delivered / float delivered | 96 / 24 | 96 / 24 | HIT |
| s1 attention: dock / float / spare dock / spare float | 48 / 16 / 16 / 48 | 48 / 16 / 16 / 48 | HIT |
| s2 scarcity A=3 K=16: dock / float / steady up | 40 / 24 / 6 | 40 / 24 / 6 | HIT |
| s2 attention dock / float | 24 / 16 | 24 / 16 | HIT |
| s3 vendor lapse: delivered / stranded window / attention | 72 / 24 / 74 | 72 / 24 / 74 | HIT |
| s4 walkaway: dock pre / recoverable / stranded / post | 48 / 48 / 144 / 0 | 48 / 48 / 144 / 0 | HIT |
| s4 walkaway: float pre / recoverable / stranded / post | 12 / 48 / 0 / 4 | 12 / 48 / 0 / 4 | HIT |
| s5 decorative rope: with / without / delta / attention | 84 / 96 / 12 / 24 | 84 / 96 / 12 / 24 | HIT |
| s6 sweep K=6..36 delivered | 144/78/56/45/34/34 | 144/78/56/45/34/34 | HIT |
| s6 float delivered | 36 | 36 | HIT |
| s6 gross win last K / lose first K | 24 / 30 | 24 / 30 | HIT |
| s6 net flip first K / net dock K=18 / net float | 24 / 20 / 12 | 24 / 20 / 12 | HIT |

Honest ledger: pre-run corrections only — D0 (s4 stranded arithmetic: 48*3=144 not 192, caught re-deriving the model invariant) and D0b (s6 accounting: burn-in subtraction vs full-period; settled on full-period both architectures — the dock's epoch-0 init-healthy transient is real delivered work — converting a predicted exact tie into the measured win/lose pair with net flip at K=24). PASS-1 38/38 HIT ZERO falsifications: the geometry is small and every cell was derived by hand twice before coding (design pass, PRED pass); the battery confirms the derivation rather than discovering new physics. E0 3/3 byte-identical, rerun-from-committed tree-clean.

claims: the-tending-is-the-tax, capacity-collapses-as-1-over-K, break-even-within-one-doubling-past-8A, the-vendor-couples-a-stranded-window, walkaway-continuation-requires-portable-state, the-decorative-rope-eats-load-rope-health

## claim: the-tending-is-the-tax
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b238
commit: 6214730
rerun: python3 /root/scratch/poc-b238/probe.py

Under attention scarcity, capacity is set by attention, not rope count.
Each tend-unit covers a rope for 2 epochs, so steady-state healthy ropes =
2A exactly regardless of K (s2 measured up=6 at every epoch A=3, K=16;
conservation over the tend-cover window). Ropes in this battery never
fail — they ROT from under-tending. The dock's failure mode is itself:
the rotation it cannot afford.

## claim: capacity-collapses-as-1-over-K
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b238
commit: 6214730
rerun: python3 /root/scratch/poc-b238/probe.py

Fixed attention A=3, K sweep 6..36 over 12 epochs: delivered 144 / 78 /
56 / 45 / 34 / 34 against float's flat 36. Doubling rope count roughly
halves delivered work — capacity = floor(24A/K). The essay's "more
moorings, more sophisticated dock" is a 1/K law with an exact measured
table, not an aesthetic preference.

## claim: break-even-within-one-doubling-past-8A
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b238
commit: 6214730
rerun: python3 /root/scratch/poc-b238/probe.py

The float system's flat 3/epoch crosses the dock between K=24 and K=30
at A=3 (8A and 10A): gross win last K=24 (45 >= 36), lose first K=30
(34 < 36). On attention-netted terms the flip lands at K=24 — dock
margin 9 < attention premium 12. The automation direction buys peak
throughput (s1: 96 vs 24, 4x) and pays the tax in the same currency;
whether the trade is right depends on A, and A is the human's tending
time, which is the actual scarce resource the essay names.

## claim: the-vendor-couples-a-stranded-window
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b238
commit: 6214730
rerun: python3 /root/scratch/poc-b238/probe.py

One lapsed subscription (vendor unpaid epochs 5-6, every ordinary rope
healthy throughout) zeros the ENTIRE dock: delivered 72 vs the 96
all-up reference, stranded window 24. The rope did not break — it was
just unpaid. Coupling concentrates the failure surface in the rope the
worker does not control and cannot repair, which is the precise shape of
"no vendor to pay" in the essay.

## claim: walkaway-continuation-requires-portable-state
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b238
commit: 6214730
rerun: python3 /root/scratch/poc-b238/probe.py

Walkaway at epoch 4 (provider gone forever): the dock strands 144 of
192 state units (only the 1-unit-per-task export is recoverable, 48) and
delivers 0 post-walkaway — no machinery, no continuation. The float
system loses its chat provider and continues repo-only at 1/epoch (post
4), strands 0, and every state unit is party-held from birth. "Each
party can walk away and keep working" is a state-portability property:
it is decided by where the bytes live, not by the disposition of the
parties.

## claim: the-decorative-rope-eats-load-rope-health
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b238
commit: 6214730
rerun: python3 /root/scratch/poc-b238/probe.py

A zero-capacity rope (carries no load, still demands its tend-unit)
costs 12 delivered tasks over 8 epochs at A=3 (96 -> 84) — and the cost
is paid by the LOAD ropes' rotation: they rot from under-tending while
the decorative rope is tended in turn. "Every rope you don't need is a
rope that can't break" sharpened by measurement: the rope you don't need
doesn't break anything; it eats the attention that keeps the ropes you
do need healthy. The audit question for any proposed addition (tool,
ceremony leg, cron) is exactly this: does it carry capacity, or does it
eat the rotation?

## Falsification

PASS-1 38/38 HIT, ZERO falsifications — pre-run corrections D0/D0b only
(hand-arithmetic and accounting-window decisions, both recorded above).
Any future edit to the sim (tend-cover window, rotation, capacity floor)
re-runs the battery: a PASS-2 miss falsifies the corresponding law.

Next: (a) re-bank over the growing manifest bank (human-blocked,
unchanged); (b) pin-fleet provisioning (supervisor ceremony, unchanged);
(c) open deployment queue unchanged: c1 vault committed-drift, c2
--preserve-wound, c3 battery knowledge pinned, c4 tick-sweep floor guard,
c5 b228/b229 verifiers, proposed-005 (O_EXCL first-claim stub) — all
awaiting Casey; (d) essay valleys remaining: sparse-minds,
deliberate-asymmetry, below-language, hook-phrases; (e) deployment
surface: none claimed — this bank already IS the float architecture;
the 1/K law is the quantitative backing for the directive's "minimize
tokens / short ticks" discipline.
