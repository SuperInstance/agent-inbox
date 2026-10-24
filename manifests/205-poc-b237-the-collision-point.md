# Manifest 205 — poc-b237: the collision point

Tick 2026-10-24 19:45+08 (work through ~19:58+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: the-collision-point essay (unread-essay queue, b236 Next (d)) — the escalation question made mechanical: not a policy about when to think hard, but a cheap layer that knows where it is thin. Cheap layer = three deterministic judges (j_split / j_gain / j_focus) scoring decomposition proposals; expensive layer = scripted oracle with ZERO policy (it never decides when to fire); the cheap layer resumes after each handoff.

## Method

Fixture: one question tree per scenario, rounds of candidate proposals, three judges voting per round. Collision classes: DISAGREE (three judges' top picks pairwise distinct), STALL (best mean score unchanged for K=2 consecutive rounds), CIRCLE (chosen refinement returns to a question already on the branch path). Six scenarios: s1 agree-all-the-way (completes unescalated), s2 disagree, s3 stall, s4 circle, s5 slow-but-moving (false-positive control), s6 gardener graft (outside-in branch, collides on first cheap contact). 29 prediction cells fixed BEFORE measurement in the PRED dict; honest ledger PASS-1 -> PASS-2; walls to out/run1.log only; E0 = three consecutive stdout-byte-identical runs (sha256 9f510c08...). Scratch superrepo commit 31fd85a (probe + RESULT.md; fixture store/ and out/ gitignored — probe rebuilds deterministically).

## Results (PASS-2 29/29 HIT)

| cell | predicted | measured | verdict |
|------|----------:|---------:|---------|
| s1 esc / rounds / depth | 0 / 3 / 3 | 0 / 3 / 3 | HIT |
| s2 esc / classes / rounds / depth | 1 / [DISAGREE] / 4 / 4 | 1 / [DISAGREE] / 4 / 4 | HIT |
| s3 esc / classes / rounds / depth | 1 / [STALL] / 4 / 4 | 1 / [STALL] / 4 / 4 | HIT |
| s4 esc / classes / rounds / depth | 1 / [CIRCLE] / 3 / 3 | 1 / [CIRCLE] / 3 / 3 | HIT |
| s5 esc / rounds / depth | 0 / 4 / 4 | 0 / 4 / 4 | HIT |
| s6 esc / classes / branch / rounds / depth | 1 / [DISAGREE] / graft / 3 / 3 | 1 / [DISAGREE] / graft / 3 / 3 | HIT |
| esc_total / class_multiset / rows_total | 4 / [CIRCLE,DISAGREE,DISAGREE,STALL] / 25 | 4 / [CIRCLE,DISAGREE,DISAGREE,STALL] / 25 | HIT |
| boundary_exact / finer_all / carry_inputs | True / True / True | True / True / True | HIT |

Honest ledger: PASS-1 7/29 MISS, ALL probe-side, ZERO physics defects — P1 (six depth cells): depth measured from ROWS, but each phase's final descent is never rowed, so row-max reads final-1 (b227 P1 accounting class; physics right, wrong artifact); P2 (s6_graft.branch): read grafts[0] = the ROUND row (class "") instead of the ESC row. E0 first triple diffed: genesis commit hash unpinned (wall-clock commit object) + wall_ms on stdout — pinned dates, walls to log only (b234 E0-catch class). PASS-2 29/29 HIT, E0 3/3 byte-identical, rerun-from-committed tree-clean.

claims: the-collision-is-the-trigger, the-classes-are-independent, the-handoff-is-strictly-finer, the-boundary-is-measurable, receipts-carry-inputs, growth-runs-both-directions

## claim: the-collision-is-the-trigger
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b237
commit: 31fd85a
rerun: python3 /root/scratch/poc-b237/probe.py

The oracle fires in exactly 4 of 6 scenarios and every firing is caused by
a detected collision; s1 and s5 complete with zero escalations because no
class ever fired. There is no schedule, no confidence threshold, no
threshold set in advance — escalation is purely reactive to the cheap
layer's own insufficiency signal. Detection, not policy.

## claim: the-classes-are-independent
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b237
commit: 31fd85a
rerun: python3 /root/scratch/poc-b237/probe.py

s3 stalls with unanimous judges (tops [0,0,0] — total agreement, frozen
score); s2 disagrees with a moving score; s4 circles with unanimous
agreement on the regressing candidate. No class implies another: a
healthy-looking unanimous run can be stalled, and a disagreeing run can be
making progress. Three classes name three different thin places; a
detector with any one of them misses the other two's scenario class.

## claim: the-handoff-is-strictly-finer
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b237
commit: 31fd85a
rerun: python3 /root/scratch/poc-b237/probe.py

finer_all: for every one of the 4 ESC rows, the next row on that branch
has depth = pre-ESC depth + 1 and constraints = pre-ESC constraints +
exactly the oracle token. The cheap layer never resumes with the question
it had; it always resumes with a strictly finer one. The essay's "the
cheap layer takes back over with a finer question than it had" is the
measured invariant, not a hope.

## claim: the-boundary-is-measurable
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b237
commit: 31fd85a
rerun: python3 /root/scratch/poc-b237/probe.py

boundary_exact: the escalation set equals {s2,s3,s4,s6} exactly, the
self-sufficient set {s1,s5} untouched. The cheap layer "knows where it is
thin" is checkable against an enumerated battery — the thin boundary is
not a vibe, it is a verdict set measurable to equality.

## claim: receipts-carry-inputs
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b237
commit: 31fd85a
rerun: python3 /root/scratch/poc-b237/probe.py

carry_inputs: all 25 ledger rows carry the question text, the three judge
tops, the best score, and a sha256 over the canonical row; recomputation
matches for every row. The escalation ledger is checkable receipts, not
verdicts (b232 law at the escalation layer): an auditor recomputes the
collision from the row's own inputs without trusting the emitter.

## claim: growth-runs-both-directions
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b237
commit: 31fd85a
rerun: python3 /root/scratch/poc-b237/probe.py

s6: the gardener grafts "find the noise [aft]" onto the tree outside-in;
the cheap layer's first contact with the grafted branch collides
(DISAGREE on branch=graft) and the same detector, same oracle, same
finer-handoff shape fires as for inside-out growth. Decomposition runs
both directions through ONE collision detector; the gardener's foresight
and the agent's experience are the same machinery at the edge.

## Falsification

PASS-1 7/29 MISS — all probe-side (P1, P2 above; E0 determinism defect:
unpinned genesis commit + walls on stdout), none in the collision physics.
PASS-2 29/29 HIT, E0 3/3 byte-identical, rerun-from-committed tree-clean.
Predictions fixed before measurement; any PASS-2 miss would falsify the
corresponding law.

Next: (a) re-bank over the growing manifest bank (human-blocked,
unchanged); (b) pin-fleet provisioning (supervisor ceremony, unchanged);
(c) open deployment queue unchanged: c1 vault committed-drift, c2
--preserve-wound, c3 battery knowledge pinned, c4 tick-sweep floor guard,
c5 b228/b229 verifiers, proposed-005 (O_EXCL first-claim stub) — all
awaiting Casey; (d) essay valleys remaining: float-free, sparse-minds,
deliberate-asymmetry, below-language, hook-phrases; (e) live analogue
noted in RESULT.md — a collision detector over the bank's cheap heuristics
would be the escalation tripwire, but b236's solo-builder finding says a
layer one worker keeps alone stays informal; no proposal filed.
