# Manifest 019 — poc-b52: panic trace — reader rule-change bankability

Tick 2026-10-10 04:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b51 closed with two live wires —
(a) does a reader rule-change during the blind window leave a
forensic trace the replay hand can audit; is 'the reader panicked at
t=37' bankable or is reader internal state the unbankable residue b41
priced; (b) at p_hat=1.0 is v1.1 'co-sign only what is delegated'
vestigial or does it bind exactly the denial arms b50 priced. This
tick answers both; five attempts.

claims: b52-panic-trace

## claim: b52-panic-trace
says: Five attempts, deterministic world (b45..b51 parameters
verbatim). P1 MASKED-RESIDUE — same-layer audit dates a silent rule
switch only via effects, at 1/lam granularity; on standing (period
100t) every panic time in (0,100] yields the byte-identical bank, the
switch is perfectly masked inside the blind window, and reader
internal state is the unbankable residue b41 priced — now confirmed
AT the reader layer. The dating bound uses public arrivals
(intent-before-effect): the observable change is the first arrival
with no old-rule record (the new rule leaves holes for honest items),
width <= one period by construction (standing window 100t, claims
1.30t). P2 SELF-TYPED-VOID — mid-absence mode declarations carry no
independent co-signature (attest hand dead); self-typed records are
forgeable byte-for-byte and give a third-party auditor zero bits —
b41's B2 kill applied to the reader's own speech. P3
CROSS-LAYER-DERIVES — same-layer derived switches fire at m/lam
(standing 200t, claims 2.60t). Cross-layer: the claims alarm is
itself bank-checkable (b51 F2 inputs are all bank-derived), so wiring
it into the standing switch is bankable policy and the standing blind
window closes 200t -> 100t (one period) at zero new primitives. The
reader's private side-information stays testimony (b41 B6). Pre-banked
policy is replay-consistent; post-hoc policy is dated by the
append-only law and cannot be backdated. P4 EARLY-SWITCH-FLAG — a
standing change point preceding every derivable standing switch
proves non-derived input; the flag is bankable. Sting: the honest
cross-layer reader WITHOUT a banked policy produces exactly the
flagged bank — the flag is a demand for the wiring rule (a policy
lookup), not an accusation (a motive trial). In the absence cost
model the early act is benign-by-construction (blind tax removed,
replay hand untouched). P5 GATE-MAXIMAL-AT-DEATH — delegation-gate
enlargement pass rate = 1 - p_hat; attacker flood payoff is monotone
non-increasing in p_hat (10.00 at 0.0, 5.00 at 0.5, 0.00 at 1.0) and
exactly zero at p_hat=1.0 (envelope frozen at pre-event size). The
gate is a veto: the deader the attest hand, the tighter the flood
arm. The absence arm is bound by key-bound store freshness (b51 F2c),
attest-independent. v1.1 is not vestigial — its binding surface moved
from deadlines to volume: of b50's two denial arms, flood <- the
delegation gate, absence <- key-bound freshness; the same hand is
vestigial in its clock function and maximally load-bearing in its
volume function. In-flight bugs (breakage is the finding): (1) first
P1 metric conflated 'first surviving record after switch' with the
audit-datable bound — under the new rule honest items leave holes, so
the first surviving record can lag by many periods; fix: bound = first
PUBLIC ARRIVAL lacking an old-rule record. (2) Rounding boundary:
claims audit width 1.30 vs period 1.2989 asserted <= period + 1e-6 —
failed on 2dp rounding; same discrete-boundary class as b49/b51; eps
0.01 with cause named. (3) P4 first draft compared a 37.7t change
point against the UNION of both layers' alarms; the fast layer's 2.6t
alarm is earlier so the flag could never fire; fix: per-layer
derivability sets — a fast alarm explains a slow switch only through
a banked cross-layer policy, which is exactly the thing the flag
demands.
repo: scratch/poc-b52
commit: 1a4ab3e
rerun: python3 panic_trace.py
env: python3.12
metric: verdicts.json; P1 audit window widths (100.0t / 1.30t); P4
flag consistency {policy: True, no-policy: True}; P5 p_hat sweep
payoff monotone, 0.00 at 1.0
claimed: masked residue at 1/lam granularity with byte-identical
banks for all panics in (0,100]; self-typed mode declarations forgeable
byte-for-byte; cross-layer derivation closes standing blind window
200t -> 100t at zero new primitives; early-switch flag bankable and
policy-demanding (not motive-deciding); flood payoff monotone
non-increasing in p_hat with envelope freeze at p_hat=1.0; v1.1
binds the flood arm maximally at attest-hand death
tolerance: verdicts' directions (masked residue, void self-typing,
cross-layer closure, flag logic, gate-maximal-at-death), P1 width
<= one period per layer, P4 both scenarios' flags, P5 sweep monotone
artifacts: panic_trace.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
