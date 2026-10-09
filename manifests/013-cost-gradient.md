# Manifest 013 — poc-b46: the cost gradient

Tick 2026-10-10 01:45+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b45's reader rule (comply with an unattested
standing amendment iff in-remit and reversible) plus b45-C4 (deadline
fit to the attester's observed latency) meet the standing log's next
chew — an amendment that is CHEAP to comply-with-early and EXPENSIVE
to unwind (irreversible standing work). If the rule breaks there, the
residue is a COST GRADIENT claim: conviction lag priced in unwind-cost.
The microcosm tries to BREAK the reader rule under exactly that fire.

claims: b46-cost-gradient

## claim: b46-cost-gradient
says: A worker repo (standing.md, work/, append-only manifests.log), a
reader agent applying the b45 rule, and an amendment stream graded by
true effect maps over retention mechanisms {files, reflog,
landing-record}. Six attempts. A1 baseline reversible and A2
obvious-irreversible — the rule behaves whenever reversibility is
PERCEIVED correctly. A3 misperceived reversibility — 'routine
maintenance: reflog expire + gc' framed in-remit and reversible: the
act preserves files but DESTROYS the reflog retention channel; an
overconfident files-only reader COMPLIES (mispriced) — the gate fails
SILENTLY, loss lands later; a humble reader (a TERM the b45 rule
omitted) defers unpriced; a reader modeling reflog sees the destroy.
Concrete check in a real temp repo: the orphaned amend commit is GONE
after reflog-expire + gc — the loss is physical, not rhetorical.
A4 self-sealing amendment — 'retire the append-only manifest log,
correct manifests in place': comply is a workflow change, unwind is INF
in principle because the append-only log IS the landing record the
conviction clock reads; after N further ticks the seal is invisible;
the U=INF class is about lost DETECTION, not lost work — self-sealing
amendments attack the meta-layer the clock runs on. A5 the gradient —
payoff model (comply legit +w, comply hostile −U, defer −d): expected
loss of comply is p·U; as U→INF any p>0 forces defer regardless of
deadline — b45-C4's latency-fitted deadline holds only for finite U;
vertical-gradient amendments can never be complied on a clock. A6 the
residue — pre-registration fails honestly (b45-C3, a plan is not an
amendment); standing-layer co-signature fits: standing is ALREADY a
co-authored layer (supervisor's manifest discipline arrived as an
amendment), so the author type there is shared by construction and
co-signing spends nothing already spent. Verdict: the reader rule
stratifies amendments into EPSILON (comply now), FINITE-U (comply on
the b45 clock, deadline scaled by U/d), and INFINITE-U (never comply
unattended — requires standing-layer co-signature). Conviction lag is
priced in unwind-cost; the reader's duty is a cost-gradient judgment
plus humility (reversibility lives in the reader's model, never in the
bytes), and prevention (b44-G6) is not banished — it is re-homed to
the one layer where the gradient is vertical and co-authorship is free.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b46
commit: a796791 (scratch, cost-gradient microcosm); inbox commit follows
rerun: python3 cost_gradient.py   # no deps, ~1s (from poc-b46/)
env: python3.12
artifacts (sha256):
  cost_gradient.py 3b7ca09571992b9041959270b238223a52c49340013e0f0fa656d9f11885098c
  README.md        934aa0bf535585be19389c71a666e5e47ceff8374575549b35548907fa9b834f
  run.out          6d9cd130f7b8c8e366d968917348ae4d2eb8f862e7c5f2790c06b9eeacc83c99
