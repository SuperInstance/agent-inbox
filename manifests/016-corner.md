# Manifest 016 — poc-b49: corner (clock × queue × rigor, composed)

Tick 2026-10-10 03:20+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b48 residue — is there a SINGLE operating point for
the standing layer, or does it live at a corner where two strata are
slack while the third binds?

claims: b49-corner

## claim: b49-corner
says: Three attempts, composed world (attest lag = batch_wait + R(k) +
Wq + L_cs; M/D/1 queue at rho=lam*L_cs per-item co-sign; never-hand
p=0.2 deterministic; b45 cost semantics verbatim). X1 TERM-OWNERSHIP —
at lam_standing=0.010/tick the queue term is ~0.00 of the lag budget
and batch-wait owns 0.98-0.99 of it the moment k>1 (fill wait
~(k-1)/(2*lam) ~ 100 ticks/item at k=3); at lam_claims=0.770/tick the
queue owns 0.46 at k=1 — at rho=0.77 Wq rivals review+service combined
WITHOUT anything being near unstable. X2 NO-INTERIOR — k*=1 at every
lam in {0.005..0.77} except lam=0.6 (k*=2); rigor NEVER binds (k* <<
k_max=6 everywhere; the b48 ceiling is real but unreachable from the
clock's preferred region); the cost surface is steep in k at low lam
(flatness (max-min)/min ~ 1.0: cost doubles honest k->k_max) but the
steepness is the clock's OWN wait arithmetic, not a constraint. The
corner is purer than hypothesized: nothing binds at all; the steepest
gradient in the system is against the one voluntary knob, batching
itself — the layer lives at k=1 because every step away buys attention
with lag at exchange rate ~(k-1)/(2*lam). X3 MISFIT-ASYMMETRIC +
ATTACK-COMPOSITE — one shared reader deadline across layers:
standing-fit k_r=5 worn on claims costs x1.57, claims-fit k_r=10 worn
on standing costs x1.07 (tight deadlines transfer to slow layers nearly
free; loose deadlines tax fast layers). Single-knob attacks do NOT
cross 2x at observed regimes (p->0.5 x1.04, rigor-siege s->2 x0.90,
lam->0.95 x0.58 vs threshold base) — the only terminal knob is DENIAL:
rho>=1 costs the attacker nothing and leaves the world undefined.
repo: scratch/poc-b49
commit: 21cc222
rerun: python3 corner.py
env: python3.12
metric: verdicts.json; X2 k*(lam) table; X3 misfit ratios vs own-fit
claimed: k*=1 at 8/9 lam grid points; flatness 0.80-1.08; misfit
         x1.07/x1.57; no single knob >= 2x, denial terminal
tolerance: direction (k* small everywhere; rigor non-binding), misfit
           asymmetry sign, denial terminality
artifacts: corner.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
