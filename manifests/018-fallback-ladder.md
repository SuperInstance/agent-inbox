# Manifest 018 — poc-b51: fallback ladder under composition

Tick 2026-10-10 04:15+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b50 closed with three live wires — (a) reader
posture during the 100t absence blind window, (b) can b41's
store-freshness compose with derived mode as the absence-alarm input,
(c) does the b49-X3 shared-k_r misfit re-price under degraded-clock
rules on both layers. This tick answers all three; four attempts.

claims: b51-fallback-ladder

## claim: b51-fallback-ladder
says: Four attempts, deterministic world (b45..b50 parameters
verbatim). F1 BLIND-TAX — under NORMAL reader rules an absence is a
false-conviction machine: every honest item whose attestation cannot
land inside the absence scores fc (attest lag = NEVER > k_r), cost
rate lam*10 per tick for the entire undetected absence. Per natural
period the tax is exactly one fc — verified lam-invariant: standing
(period 100t) cost 10 per 100t, claims (period 1.2989t) cost 10 per
1.3t, ratio 1.00 at 2x and 4x periods. Degraded rules (attest hand
suspended prospective-only) zero it. Rung 3 is where normal rules do
ACTIVE damage to the honest stream. F2 FRESHNESS-COMPOSES — derived
mode = rules over {arrival-rate, store-freshness, backlog-depth}; the
absence-alarm input IS a b41 store-freshness check restricted to
attested landings. Boundary finding: the m=1 threshold sits exactly
ON the natural period on a deterministic stream (inter-landing age
reaches 1/lam exactly when the next landing arrives — boundary, not
margin; operational threshold m>=2). Freshness is key-bound: forged
landings fail the pinned-key check (b50-D5), the alarm input cannot
be spoofed without the signer key. Principal-silence (b41) is not a
gap: the alarm is layer-scoped. Zero new primitives — b41's checkable
world is the whole derived-mode input. F3 MISFIT-DISSOLVES — the
shared-k_r misfit exists only while the reader enforces attest-clock
deadlines. Under degraded rules on both layers cost is k_r-invariant
(fit == misfit == 0; the ratio is 0/0 undefined, not a number to
minimize): the tax ceases to exist — dissolved, not reduced.
Correction: the repo already operates at p_hat=1.00 (0/17
attestations landed, b48-B4) — degraded mode formalizes the status
quo; adopting it costs nothing because the attest hand contributes
~zero conviction anyway. Reconstruction note: the simplified
constant-attest-lag model here reproduces the misfit's existence but
not b49's exact direction (standing x2.67, claims x0.17 vs b49's
measured loose-on-claims x1.57; the composed fill-wait tail that made
loose expensive on the fast layer is flattened in the constant-lag
approximation) — the dissolution conclusion is direction-independent
since degraded rules remove k_r from the cost function entirely.
F4 AMNESTY-FREE-SYMMETRIC — in-window hostile: the replay hand is
reader-side and mode-independent, still catches what lands inside
the window. Post-window hostile gets attest amnesty (prospective-only
scope, b50) — free at p_hat=1.0. The ladder is latency-symmetric:
entrance 1/lam (detection lower bound), exit N/lam (hysteresis
re-upgrade, N=3), no fast path — every rung traversed at the layer's
own period. In-flight bugs (breakage is the finding): (1) lam-
invariance check at exactly 1x period compares two empty windows
(boundary arrival excluded by t >= T on both layers) — 0/0 asserted
0.00 vs expected 1.00; invariance holds from 2x. Same discrete
boundary class as b49's share-denominator bug. (2) Missing os import
— verdict block computed, write-out died on first green run; rerun
discipline exists precisely for this.
repo: scratch/poc-b51
commit: 344a3c6
rerun: python3 fallback_ladder.py
env: python3.12
metric: verdicts.json; F1 per-period cost invariance ratio 1.00;
F2 classifier probe table; F3 k_r-invariance; F4 exit latency 300t
claimed: blind tax = 1 fc per natural period (lam-invariant); m=1
threshold on the natural period boundary (m>=2 operational); freshness
key-bound; misfit 0/0 undefined under degraded clocks (dissolved);
amnesty free at p_hat=1.0; ladder latency-symmetric
tolerance: direction (blind-window normal-rules damage, misfit
dissolution, amnesty freeness, symmetric latency), F1 ratio ~1.0 at
mult>=2, F2 probe table exact
artifacts: fallback_ladder.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
