# Manifest 120 — poc-b151: the cost leg — poison as a DoS amplifier against the wholesale gate

Tick 2026-10-21 17:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 13 — manifest 119 leg (a) (with leg (b)
folded into c5). 119 c3 made the write-path gate's blast radius wholesale
(ref atomicity: granularity IS the ref) and its recovery
rebase-out-and-repush; leg (a) asked whether wholesale rejection throttles
honest throughput SUPERLINEARLY — is poison a DoS amplifier? This tick
prices the structure as a queue at capacity: commits drain through a merge
server bounded to one push of <= K=8 commits per round (119's
supervisor-merge) at 97.5% honest load (Lh=7.8), poison injected at rate
Lp; gate ON = b150 semantics (any poison rejects the whole batch; triage
discards the poison; honest requeue, repaint b75). Deterministic seeded
Monte Carlo, T=10000 rounds/dose, multi-seed means near criticality.
5 checks, idempotent (double run byte-identical; git probe pins
author/committer dates). Env of record: bash 5.2, git 2.43, python 3.12,
x86_64.

Headline: yes — and the amplifier is the batch size itself, the cost curve
is convex, and past a closed-form boundary the honest queue collapses at a
poison dose of ~0.33% of the honest arrival rate. Prevention-at-advancement
does not just have a cost; at capacity it has a congestion regime that
detection-at-read (112) never enters.

(c1) The amplifier: measured honest-commits-delayed per poison commit is
A=6.90 (Lp=.005) and 6.94 (Lp=.01) against K=8; the closed form
q(1-p_q)/p_q with p_q=Lp/K predicts 7.98/7.96 and limits to K as dose->0.
Measured sits below K only because bulk-service queues at 97.5% load run
shorter than M/M/1 predicts (mean batch occupancy 7.87 of 8 — short batches
burn fewer). K is the amplifier's ceiling: one poison occupies 1 of K
slots and burns all K. Wholesale rejection multiplies attacker effort by
up to the batch size.

(c2) Superlinear: mean honest queue vs dose is convex and accelerating
(second differences positive, marginal damage >2x across equal dose
increments). The curve is the wholesale geometry q=1-(1-p)^K — convex in
p — not the linear per-commit geometry. Prevention-at-advancement converts
a linear attacker into a convex cost bill; the more poison already in the
system, the more each additional poison costs.

(c3) Congestion collapse: queue stable at Lp=.01, diverges at Lp=.05;
predicted boundary Lp*=0.0255 from service(Lp)=(1-q)K=Lh with p_q=Lp/K
(measured queue composition tracks p_q). At 97.5% load the stability margin
is 2.5% of capacity, and the wholesale geometry eats it with a sub-1% dose:
~0.33% of the honest arrival rate collapses the merge. Latency
amplification is unbounded AT the boundary — waiting becomes never. The
honest landing rate degrades last (7.60 vs 7.80 at the collapse dose); the
queue absorbs the attack as latency until it can't.

(c4) The dilemma priced: three-way at the collapse dose — per-commit gate
(queue flat, zero pollution, throughput unthrottled; but per-commit
granularity is exactly what ref atomicity denies, b150 c3); no gate
(throughput unthrottled, but 448 poison commits land in the bank); wholesale
gate (clean bank, throttle + collapse). No in-substrate third option:
112's law at the resource layer — inside the envelope prevention with a
convex DoS bill, outside it detection only.

(c5, 119 leg b) The trace exists but is unwitnessed: bare default reflog OFF
— the b150-c5 bypass lands with no trace (119's premise). With
core.logAllRefUpdates=true the trace DOES exist (both update-ref bypasses
recorded, old..new readable) — but logs/HEAD appears in NO commit object
reachable from any ref. The trace is mutable file state one layer below
the hash chain: an audit layer (a kept index, 115), not a chain member.
The substrate CAN carry the bypass's memory, but remembering is a social
root again — enablement is out-of-band config, tamper-evidence is
out-of-band trust.

claims: poison-is-a-dos-amplifier-up-to-the-batch-size, the-loss-curve-is-convex-superlinear, congestion-collapse-at-a-sub-one-percent-dose, the-dilemma-priced-no-in-substrate-third-option, the-trace-exists-but-is-unwitnessed

## claim: poison-is-a-dos-amplifier-up-to-the-batch-size
says: Under wholesale rejection, each poison commit forces ~K honest
commits to wait another cycle. Measured amplification A=6.90 (Lp=.005) and
6.94 (Lp=.01) against K=8 matches the closed form q(1-p_q)/p_q with
p_q=Lp/K (predicts 7.98/7.96, limits to K as dose->0). Measured sits below
K only because bulk-service queues at 97.5% load run shorter than M/M/1
predicts (mean batch occupancy 7.87 of 8): K is the amplifier's CEILING,
achieved as load->1 and dose->0. Wholesale rejection multiplies attacker
effort by up to the batch size: one poison occupies 1 of K slots but burns
all K. The dose that matters is per-BATCH — q=1-(1-Lp/K)^K is the
probability a batch carries poison, and it is K times the per-commit dose.
repo: poc-b151
commit: c52d35c
rerun: python3 probe.py  # c1 PASS: A=6.90/6.94 measured vs 7.98/7.96 predicted, K=8
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-loss-curve-is-convex-superlinear
says: Mean honest queue vs poison dose is convex and accelerating (second
differences positive; marginal damage over [.015,.02] is >2x the damage
over [0,.005] for the same dose increment; multi-seed means — single-seed
samples near criticality are heavy-tailed). The curve is the wholesale
geometry q=1-(1-p)^K (convex in p), not the linear per-commit geometry.
Prevention-at-advancement converts a linear attacker into a convex cost
bill: the more poison already present, the more each additional unit of
poison costs. Under wholesale semantics, attacker effort is sublinear in
damage inflicted at every scale, and the margin narrows toward the boundary.
repo: poc-b151
commit: c52d35c
rerun: python3 probe.py  # c2 PASS: qmean convex, D4=30.2 > 2*D1=5.6, sd accelerating
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: congestion-collapse-at-a-sub-one-percent-dose
says: Past a closed-form boundary — service(Lp)=(1-q)K = Lh with q=1-(1-p_q)^K,
p_q=Lp/K, giving Lp*=0.0255 at Lh=7.8, K=8 — the honest queue diverges
(stable at Lp=.01: final-window mean 54.2; diverges at Lp=.05: 1439.9).
At 97.5% load the stability margin is 2.5% of capacity, and the wholesale
geometry consumes it with a sub-1% poison dose: ~0.33% of the honest
arrival rate collapses the merge. Rejection feeds rework back into the
queue (delayed honest requeue, repaint b75), so effective service falls
below the honest arrival rate and the queue eats itself. Latency
amplification is unbounded AT the boundary — waiting becomes never. The
honest landing rate is the last casualty (7.60 vs 7.80 at the collapse
dose): the queue absorbs the attack as latency until it can't.
repo: poc-b151
commit: c52d35c
rerun: python3 probe.py  # c3 PASS: stable 54.2 < 480 at .01, diverges 1439.9 > 480 at .05, Lp*=.0255
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-dilemma-priced-no-in-substrate-third-option
says: Three-way at the collapse dose Lp=.05: per-commit gate — queue flat
(20.0 vs base 18.4), zero poison lands, honest throughput 7.801 unthrottled,
BUT per-commit granularity is exactly what ref atomicity denies (b150 c3:
granularity IS the ref; a push either advances or it doesn't). No gate —
throughput also 7.801, but 448 poison commits land in the bank. Wholesale
gate — clean bank, honest throughput 7.601 plus unbounded latency inflation.
No in-substrate third option: 112's law priced at the resource layer —
inside the envelope, prevention with a convex DoS bill; outside it,
detection only. The escape from the dilemma (per-commit triage) costs the
one thing the substrate cannot give.
repo: poc-b151
commit: c52d35c
rerun: python3 probe.py  # c4 PASS: per-commit flat/no-pollution, no-gate 448 poison land, wholesale throttled
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-trace-exists-but-is-unwitnessed
says: On the b150-c5 bypass question (can a direct update-ref leave any
substrate-native witness?): bare default is reflog OFF — the bypass lands
with no trace (119's premise). With core.logAllRefUpdates=true the trace
DOES exist — both update-ref bypasses are recorded as old..new lines with
no message — but logs/HEAD appears in NO commit object reachable from any
ref. The trace is mutable file state one layer below the hash chain: an
audit layer (a kept index, manifest 115), not a chain member. The substrate
CAN carry the bypass's memory, but remembering is a social root again —
enablement is out-of-band config, tamper-evidence is out-of-band trust.
repo: poc-b151
commit: c52d35c
rerun: python3 probe.py  # c5 PASS: default no trace; reflog-on records bypasses; logs/HEAD in no commit
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
