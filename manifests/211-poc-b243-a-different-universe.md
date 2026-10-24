# Manifest 211 — poc-b243: a different universe

Tick 2026-10-25 00:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: a-different-universe essay
(second-to-last unmined piece on the standing directive's start list; b242
Next (d)) — every substrate is its own universe with its own ground truth;
the agent renders into each universe according to that universe's physics;
what the agent can be in each place is decided by what that place innately
does. Geometry: six universes (git=memory/DAG, arduino=physical/world,
edge=distributed/no-center, oracle=patience/always-on, laptop=metal/GPU-
parallel-hungry-sleeps, kimi=slow-mind/30-min-ticks); six intents
(REMEMBER, WITNESS, ANSWER, COMPUTE, PERSIST, DELIBERATE); each
(intent, universe) NATIVE (cost 1) / RENDERED (cost 5, via proxy body) /
ABSENT (no mechanism — loud failure); routing HOP=10 per handoff;
witness event-horizon: only a t0 arduino-native body IS the event, every
render is a different moment; sleep is a latency class (laptop ≤8, kimi
≤30, oracle/edge/git/arduino 0); COMPUTE(6 units) minutes 1/3/6/180
across laptop/edge/oracle/kimi. 78 exact prediction cells fixed BEFORE
measurement in PRED. No RNG, no floats in the decision path, no clock,
no git calls in the probe.

## Method

Pure deterministic sim (no fixture store; no git-dependent cells; no RNG).
Walls to out/run1.log only; stdout = battery table. E0 = three consecutive
stdout-byte-identical runs (da49d071091ec833...). Scratch superrepo commit
192cd6f (probe.py + RESULT.md + run.sh + out/).

## Results (PASS-2 78/78 HIT; PASS-1 76/78, two prediction-side falsifications)

| cell | predicted | measured | verdict |
|------|----------:|---------:|---------|
| s1 census REMEMBER_git | N | N | HIT |
| s1 census REMEMBER_arduino | A | A | HIT |
| s1 census REMEMBER_edge | R | R | HIT |
| s1 census REMEMBER_oracle | R | R | HIT |
| s1 census REMEMBER_laptop | R | R | HIT |
| s1 census REMEMBER_kimi | R | R | HIT |
| s1 census WITNESS_git | R | R | HIT |
| s1 census WITNESS_arduino | N | N | HIT |
| s1 census WITNESS_edge | R | R | HIT |
| s1 census WITNESS_oracle | R | R | HIT |
| s1 census WITNESS_laptop | R | R | HIT |
| s1 census WITNESS_kimi | R | R | HIT |
| s1 census ANSWER_git | R | R | HIT |
| s1 census ANSWER_arduino | R | R | HIT |
| s1 census ANSWER_edge | N | N | HIT |
| s1 census ANSWER_oracle | R | R | HIT |
| s1 census ANSWER_laptop | R | R | HIT |
| s1 census ANSWER_kimi | R | R | HIT |
| s1 census COMPUTE_git | A | A | HIT |
| s1 census COMPUTE_arduino | A | A | HIT |
| s1 census COMPUTE_edge | R | R | HIT |
| s1 census COMPUTE_oracle | R | R | HIT |
| s1 census COMPUTE_laptop | N | N | HIT |
| s1 census COMPUTE_kimi | R | R | HIT |
| s1 census PERSIST_git | R | R | HIT |
| s1 census PERSIST_arduino | R | R | HIT |
| s1 census PERSIST_edge | R | R | HIT |
| s1 census PERSIST_oracle | N | N | HIT |
| s1 census PERSIST_laptop | R | R | HIT |
| s1 census PERSIST_kimi | R | R | HIT |
| s1 census DELIBERATE_git | A | A | HIT |
| s1 census DELIBERATE_arduino | A | A | HIT |
| s1 census DELIBERATE_edge | A | A | HIT |
| s1 census DELIBERATE_oracle | R | R | HIT |
| s1 census DELIBERATE_laptop | R | R | HIT |
| s1 census DELIBERATE_kimi | N | N | HIT |
| s2 fails_W git/arduino/edge/oracle/laptop/kimi | 1/2/1/0/0/0 | 1/2/1/0/0/0 | HIT |
| s2 fails_T git/arduino/edge/oracle/laptop/kimi | 1/2/0/0/0/0 | 1/2/0/0/0/0 | HIT |
| s3 routed_W | 23 | 23 | HIT |
| s3 routed_T | 23 | 23 | HIT |
| s4 naive_W_oracle | 15 | 15 | HIT |
| s4 naive_W_laptop | 15 | 15 | HIT |
| s4 naive_W_kimi | 11 | 11 | HIT |
| s4 naive_T_edge | 11 | 11 | HIT |
| s4 naive_T_oracle | 15 | 15 | HIT |
| s4 naive_T_laptop | 11 | 11 | HIT |
| s4 naive_T_kimi | 15 | 15 | HIT |
| s5 witness routed fidelity | 1 | 1 | HIT |
| s5 witness naive oracle/laptop/kimi | 0/0/0 | 0/0/0 | HIT |
| s5 witness fabricated git | 0 | 0 | HIT |
| s6 compute min laptop/edge/oracle/kimi | 1/3/6/180 | 1/3/6/180 | HIT |
| s7 deadline routed_T | 1 | 1 | HIT |
| s7 deadline naive edge/oracle/laptop/kimi | 1/1/1/0 | 1/1/1/0 | HIT |
| s8 horizon arduino native | THE_EVENT | THE_EVENT | HIT |
| s8 horizon oracle proxy | DIFFERENT | DIFFERENT | HIT |
| s8 horizon kimi proxy | DIFFERENT | DIFFERENT | HIT |
| s8 horizon git fabricated | DIFFERENT | DIFFERENT | HIT |
| s9 wait laptop/kimi/oracle | 8/30/0 | 8/30/0 | HIT |

PASS-1 falsifications: s4_naive_T_laptop PRED 15 MEAS 11 and s4_naive_W_kimi
PRED 15 MEAS 11 — both hand-arithmetic forgot the home universe's native
intent subsidizes the naive plan (COMPUTE native on laptop: 1+5+5;
DELIBERATE native on kimi: 5+5+1). Prediction-side only, zero physics
defects (the b229 P3 class). Predictions corrected; physics untouched.

claims: the-census-is-the-deployment-question, the-soul-is-distributed-by-construction, the-home-universe-subsidizes-but-cannot-witness, the-now-is-the-innate-part, compute-time-is-a-physics-constant, sleep-is-a-latency-class

## claim: the-census-is-the-deployment-question
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b243
commit: 192cd6f
rerun: python3 /root/scratch/poc-b243/probe.py

The essay's one-line biographies ARE a capability matrix. s1: every intent
has exactly one native universe (REMEMBER→git, WITNESS→arduino,
ANSWER→edge, COMPUTE→laptop, PERSIST→oracle, DELIBERATE→kimi); every
other cell is RENDERED or ABSENT. "What is innate here" is answerable
before any spec sheet is read — the census is six columns and each
column's N-cells are that universe's physics.

## claim: the-soul-is-distributed-by-construction
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b243
commit: 192cd6f
rerun: python3 /root/scratch/poc-b243/probe.py

s2/s3: mission W needs arduino+git+kimi, mission T needs laptop+edge+git;
no single universe covers either mission's full vocabulary at native
fidelity. Min-cost full-fidelity routing = 3 native ops + 2 handoffs = 23
for both. The same soul walks into every room, but no room is home —
rendering is not an optimization, it is the condition of being anywhere.

## claim: the-home-universe-subsidizes-but-cannot-witness
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b243
commit: 192cd6f
rerun: python3 /root/scratch/poc-b243/probe.py

s4/s5: all-on-kimi W costs 11 (DELIBERATE native subsidizes 4 of the
emulation tax) vs routed 23; all-on-laptop T costs 11 similarly. Naive is
CHEAPER than routed — but every naive plan's witness reads fidelity 0.
Routing buys fidelity, not cost; the home subsidy is exactly the price of
the lossy axis. Cost accounting alone cannot see what rendering loses.

## claim: the-now-is-the-innate-part
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b243
commit: 192cd6f
rerun: python3 /root/scratch/poc-b243/probe.py

s8: only a witness dispatched at t=0 by an arduino-native body IS the
event; a proxy at +1 min, +30 min, or a fabricated claim (git) is
DIFFERENT. Real-time is not speed — it is being there when the world
moves. "You don't ask the cloud to feel a voltage" is measurable: the
cloud's witness is always about a different moment; a committed record is
a claim about a moment, never the moment (b204 at substrate layer).

## claim: compute-time-is-a-physics-constant
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b243
commit: 192cd6f
rerun: python3 /root/scratch/poc-b243/probe.py

s6/s7: 6 units = 1 min on metal, 3 at the edge, 6 on the patient spine,
180 on the slow mind. Against a 10-min deadline every plan whose compute
leg renders onto metal passes and all-on-kimi fails. A deadline is a
statement about which clock the mission runs on — the slow mind is not a
slow computer but a different clock.

## claim: sleep-is-a-latency-class
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b243
commit: 192cd6f
rerun: python3 /root/scratch/poc-b243/probe.py

s9: arrival waits are 8 (laptop wake), 30 (kimi tick), 0 (oracle/edge/git/
arduino). Patience is not the absence of sleep but a zero-latency promise;
metal is fast but periodically unconscious; the slow mind is conscious but
quantized. Three kinds of always-there, three different latencies.

## Falsification

Any edit to CENSUS, costs, HOP, delays, or mission sets re-runs the battery:
a miss falsifies the corresponding law. Most exposed: the-now-is-the-innate-part
(dies if WITNESS_DELAY_MIN[arduino] != 0) and the census (each intent's
native universe is unique by construction — break uniqueness and s2/s3
collapse).
