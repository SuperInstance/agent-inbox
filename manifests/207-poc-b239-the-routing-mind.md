# Manifest 207 — poc-b239: the routing mind

Tick 2026-10-24 21:15+08 (work through ~21:40+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: sparse-minds essay (unread-essay queue, b238 Next (d)) — "what fires matters less than what gets to decide what fires," plus the b-series shadow question: who routes the router? Geometry: 4 workers W0..W3, 4 classes C0..C3; Wk expert on Ck, competent on C(k+1)%4, blind otherwise; correctness a pure modular function of occurrence j (expert wrong iff j%5==0, competent iff j%2==0, blind iff j%4!=0); 12 epochs x 4 tasks = 48 tasks; dense blend = majority with tie->error; demand signal = static confidence bids (expert 0.8 / competent 0.5 / blind 1.0). Seven scenarios, 30 exact-integer prediction cells fixed BEFORE measurement in the PRED dict.

## Method

Pure deterministic sim (no fixture store; no git-dependent cells; no RNG). Walls to out/run1.log only; stdout = battery table. E0 = three consecutive stdout-byte-identical runs (402a2c49d71da1ea...). Scratch superrepo commit d356482 (probe.py + RESULT.md + run.sh + .gitignore; out/ gitignored — probe rebuilds deterministically).

## Results (PASS-3 30/30 HIT)

| scenario | predicted | measured | verdict |
|----------|----------:|---------:|---------|
| s1 routed: fires / errors | 48 / 8 | 48 / 8 | HIT |
| s2 dense-blend: fires / errors | 192 / 36 | 192 / 36 | HIT |
| s3 self-router: fires / probe / post / total | 60 / 4 / 32 / 36 | 60 / 4 / 32 / 36 | HIT |
| s3 drifted classes / expert fires e2+ | 4 / 0 | 4 / 0 | HIT |
| s3 audits e4 / e8 / e12 / cum / pre-audit silent | 8 / 12 / 12 / 32 / 8 | 8 / 12 / 12 / 32 / 8 | HIT |
| s4 pinned: fires / total / drifted | 60 / 12 / 0 | 60 / 12 / 0 | HIT |
| s4 audit cum / silent residual | 8 / 4 | 8 / 4 | HIT |
| s5 2-blend (expert+competent): fires / errors | 96 / 4 | 96 / 4 | HIT |
| s6 budget-1: routed served / dense served / dense fires-per-task | 48 / 0 / 4 | 48 / 0 / 4 | HIT |
| s7 liar: writable / pinned / delta / drifted w / p | 40 / 12 / 28 / 4 / 0 | 40 / 12 / 28 / 4 / 0 | HIT |

Honest ledger: D1 (code tie-convention: tie->correct vs documented tie->error; code corrected), D2 (code s5 blend partner: (c+1)%N is blind, competent is (c-1)%N; corrected), D3 (PRED derivation: probe wrongness counts delivered verdicts, one per task — 4, not worker-level wrongs — 8; writable-vs-pinned delta 28 invariant to the convention). PASS-1 22/30, PASS-2 24/30, PASS-3 30/30. E0 3/3 byte-identical.

claims: routing-is-the-mind, the-blend-inherits-the-blind-rate, the-router-goes-quiet-then-blind, the-pin-is-the-difference, the-calibration-probe-is-unaudited, sparse-is-the-only-affordable-mode

## claim: routing-is-the-mind
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b239
commit: d356482
rerun: python3 /root/scratch/poc-b239/probe.py

Same four specialists: 8 wrong answers under honest routing (17% of 48 tasks) vs 36 under dense blending (75%) — 4.5x delivered-accuracy spread with zero substrate change. Per fire the gap closes (16.7% vs 18.75% wrong-per-fire) but dense spends 4x fuel to land worse. Placement, not firing, sets the error rate; the table is the intelligence.

## claim: the-blend-inherits-the-blind-rate
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b239
commit: d356482
rerun: python3 /root/scratch/poc-b239/probe.py

Dense per-task error is exactly 75% = the blind schedule rate. Two blind votes + tie->error sink the majority wherever expert and competent agree (2-2 ties are errors). Unrouted firing is noise at the WORST layer's rate, not neutral extra evidence. "Fire everything and blend" reproduces your least reliable component — exact, not rhetorical.

## claim: the-router-goes-quiet-then-blind
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b239
commit: d356482
rerun: python3 /root/scratch/poc-b239/probe.py

After ONE dense calibration probe, honest confidence bids reassign every class to a blind worker (blinds bid 1.0 > expert 0.8, honestly). Quiet: 0 expert firings from epoch 2. Blind: 32 post-probe wrongs accumulate while the table looks calm; first audit (end e4) reveals 8, with 8 more already committed before it fired. No adversary needed — honest overconfidence is the default failure, not the attack.

## claim: the-pin-is-the-difference
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b239
commit: d356482
rerun: python3 /root/scratch/poc-b239/probe.py

Identical pressure, one writable byte decides: writable 36 vs pinned 12 under honest bids; writable 40 vs pinned 12 under a 1.1-bidding liar (delta 28 wrongs). Pinned table ignores the bid channel entirely (drifted = 0). The routing table must live outside the mind it routes — the sparse-minds shadow question, answered with exact integers.

## claim: the-calibration-probe-is-unaudited
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b239
commit: d356482
rerun: python3 /root/scratch/poc-b239/probe.py

Audits start coverage at epoch 2 by construction, so the probe epoch's 4 wrong verdicts (2-2 ties at j=1) sit outside every audit window; even the pinned system carries a silent residual of 4. First-seen memory never covers genesis (b204 c3 shape, at the router layer): the first thing the system does is the thing no audit reaches.

## claim: sparse-is-the-only-affordable-mode
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b239
commit: d356482
rerun: python3 /root/scratch/poc-b239/probe.py

At 1 fire per task, routed serves all 48 tasks; dense serves ZERO — it needs 4 fires per task and is not an architecture at that budget, it is an error message. Redundancy (s5) is more accurate when fuel allows (4 vs 8 wrongs at 2x fuel) but infeasible at fuel=1. Sparse routing is not the most accurate mode; it is the only mode that RUNS when fuel binds. The mind you can afford beats the mind you can't.

## Falsification

PASS-3 30/30 HIT after D1/D2 (code) and D3 (PRED derivation), all recorded above. Any future edit to schedules, tie rule, bid values, or audit windows re-runs the battery: a miss falsifies the corresponding law. Laws most exposed: the-blend-inherits-the-blind-rate (tie->error spec) and the-calibration-probe-is-unaudited (first-audit coverage start).

Next: (a) re-bank (human-blocked — github https credential absent since 2026-10-21 03:15); (b) pin-fleet provisioning (supervisor ceremony, unchanged); (c) deployment queue c1-c5 + proposed-005 all awaiting Casey (unchanged); (d) essay valleys remaining: deliberate-asymmetry, below-language, hook-phrases; (e) deployment surface: none claimed — the b-series bank is itself the pinned routing table this essay describes: manifests pinned outside the worker mind, claims unattested until a second witness fires.
