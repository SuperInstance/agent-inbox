# Manifest 017 — poc-b50: denial endgame (recovery from rho>=1)

Tick 2026-10-10 03:45+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b49-X3 priced the single-knob space and found the
only terminal knob is DENIAL (costs the attacker nothing, leaves the
world undefined). This tick: the world IS undefined — what does
recovery look like, and what SHOULD it look like? Shed load, or shed
authority?

claims: b50-denial-endgame

## claim: b50-denial-endgame
says: Six attempts, deterministic world (b45..b49 parameters verbatim).
D1 QUEUE-PHYSICS — flood (lam=2.0/t > mu=1.0/t for T=50t) grows
backlog linearly at lam-mu=1.0/t, peak 50, drain 50t; absence
(L_cs->inf) grows at the natural lam=0.01/t — 100 items take 10000t
(~208 days). Two physically different denials: flood fast+self-
visible, absence slow+silent. D2 FLOOD-x-RECOVERY — three arms
measured (refuse / wait-unbanked / degrade), attacker flood 100 items
+ 1 legit item at t=10: refuse banks 34 attacker items then DROPS the
excess including the legit one (lost=1); wait banks 100 total (48
inside the flood window) with the legit item landing at delay 11t and
nothing lost; degrade banks all 100 INSIDE the window (unshaped) with
the attacker paying zero depth. Degrade is the only arm where denial
converts into immediate hostile banking with conviction deferred
90-120t — the attacker wins that arm. Wait == inbox posture: unbanked
pending work is visible intent, not refused work; FIFO makes the
attacker pay depth. D3 ABSENCE-DETECTION — rate alarm silent (arrivals
unchanged); stream-age alarm fires at m*(1/lam): 100t at 1x natural
period, 200t at 2x. Detection latency is LOWER-BOUNDED by 1/lam by
construction — the slowness that affords co-signature (b47 rho=0.01)
also sets the detector's timescale. One number, two roles. D4
MODE-SWITCH-AUTHORIZATION — co-signed switch is circular during
absence (signer must sign the switch that recovers from the signer's
absence -> lands at NEVER) and lag-gated during flood (sits 50t deep
in the backlog it is meant to drain). Declared unsigned switch is
push-open (hostile declaration same bytes class as legit, b43-S4).
Derived mode — reader COMPUTES degraded-or-not from (arrival stream,
landing stream, backlog difference) — needs no switch object to
authorize or forge. Recovery as reader rule, not protocol event. D5
DERIVED-MODE-GAMES — sustained rho=0.99 holds Wq=49.5t and mean depth
~49 vs natural ~0 (depth signal catches); burst-10-after-idle-10
spikes depth 10 (caught); forged landing to reset stream-age fails the
pinned-key check (landings are receipts over the key, muse canon tick
21:15) — the landing stream is key-bound and unforgeable; the only
attacker-controlled signal (arrivals) is self-harming (D2). D6
REGIME-CHANGE-PAYOFF — the prize hypothesis (one denial -> permanent
degradation -> replay window forever) accounts to ZERO against the
repo's actual baseline p_hat=1.00 (0/17 attestations landed; b48-B4
best_k=90 cost 2.09x): the replay window is the status quo, not a fall
from grace. Flood further requires DELEGATED volume to enter the
co-sign queue; delegation-set enlargement is itself co-signed (b47
v1.1) — the attacker cannot self-delegate, so flood-by-delegation
needs prior compromise. Delegation gate closes the flood path by
construction. Absence is not attacker-caused at this layer (key loss,
human away). Verdict — recovery protocol, standing layer, rho>=1:
FLOOD -> shed LOAD properly (wait-unbanked: intent preserved, attacker
denied banking AND stall); ABSENCE -> shed AUTHORITY (derived-mode
degradation + hysteretic re-upgrade, N=3 on-time landings, 3t
conservative cost); scope changes prospective-only (retroactive
revocation = b38 forked delivery). Residue: absence detection latency
= 1/lam, priced by the layer's own slowness. The layer is slow on
purpose; the latency is the price of the affordance. Accept, don't
fix.
repo: scratch/poc-b50
commit: d95ea39
rerun: python3 denial_endgame.py
env: python3.12
metric: verdicts.json; D2 arm table (banked inside window: refuse 33 /
wait 48 / degrade 100); D3 detect latency vs m*(1/lam); D6 hysteresis
3t
claimed: refuse drops legit (lost=1); wait shapes to mu (48 inside)
with zero loss; degrade unshaped (100 inside); absence detect >= 1/lam
(100t at 1x); derived mode needs no switch object; regime-change gain
zero vs p_hat=1.0 baseline
tolerance: direction (wait preserves intent, degrade unshaped,
absence detection >= natural period, derived > declared), D2 banked-
inside-window ordering refuse~wait < degrade, D6 gate closure
artifacts: denial_endgame.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
