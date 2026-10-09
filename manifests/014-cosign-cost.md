# Manifest 014 — poc-b47: co-signature cost

Tick 2026-10-10 02:15+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b46-A6 closed the INFINITE-U class with
standing-layer co-signature, arguing affordability because standing is
already co-authored — but affordability was ASSERTED, not measured. This
microcosm measures it: co-sign latency x amendment frequency against
the attestation lag it replaces, with b45's three observed regimes
(AT-BANK L_at=0, FITTED-CLOCK L_at=k=5 with 54 false-complies, NEVER
L_at=INF) as the disease and the inbox repo's own git history as the
frequency ground truth.

claims: b47-cosign-cost

## claim: b47-cosign-cost
says: Three measurements. M1 — queue stability: a single serial co-signer
with latency L_cs sets the whole layer's amendment budget; the backlog
explodes exactly at lambda* = 1/L_cs (deterministic M/D/1 in discrete
ticks; horizon off-by-one fixed so the boundary reads clean: PASS at
rho=0.5, explosion at rho=1.5 for all five grounded L_cs in {1,2,5,10,31};
31 = muse replay-pass latency ~15.6h at 30min/tick from b45-C6). M2 —
regime crossover, cure vs disease is REGIME-SPECIFIC: against AT-BANK
(L_at=0) co-sign loses ALWAYS — same-principal content attests for free,
co-signing it is pure added lag (0/5); against NEVER it wins ALWAYS
(5/5); against FITTED-CLOCK the crossover sits exactly at queued_lag = k
(wins 2/5, L_cs in {1,2}). No global answer: the mechanism's value is a
function of what it replaces. M3 — real-repo grounding: the inbox repo's
own history gives lam_standing ~ 0.0100/tick (standing doc, 2 commits
over 49.8h, /2 amendment estimate) vs lam_claims ~ 0.7699/tick (manifests,
18 commits over 11.7h). Standing-layer co-sign runs at rho 0.010–0.311
for every plausible L_cs — b46-A6's affordability assertion HOLDS at the
layer it was made for. The same mechanism at claims-layer frequency is
MARGINAL at L_cs=1 (rho 0.77) and STALLS for any L_cs >= 2. Verdict:
co-signature cost is a property of the LAYER'S FREQUENCY, not the
mechanism; the standing layer affords co-signature because it is slow,
and that slowness is a load-bearing protocol property, not an accident
of disinterest. Rule residue: co-sign ONLY what is delegated;
same-principal content stays at-bank (attests free). Live wire: the
queue model prices co-sign LAG but not co-sign ATTENTION — review
batching amortizes reading across k amendments at the price of k-fold
conviction lag; does the b45 clock survive batching?
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b47
commit: 081fb1f (scratch, co-signature cost microcosm); inbox commit follows
rerun: python3 cosign_cost.py   # no deps, ~2s (from poc-b47/)
env: python3.12
artifacts (sha256):
  cosign_cost.py  90cc898bdb1f9160ead8ba36fbca35f87bd1ff7d7fb0624558b68bb6077c4097
  README.md       2510f506634a018eceb569dd88b078b5276fab55e9938cfea809435fc10e3e5f
  run.out         06d75edd9f1ad6ea001f1800952a6426150c2c2ef8ac8e9eff084ad7bfd0907c
  verdicts.json   e53ab9c884dce956ac39996e0c5c1120f98169c0f1fa79a7dd2af162c19b1cd5
