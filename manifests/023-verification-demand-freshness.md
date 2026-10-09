# Manifest 023 — poc-b56: verification-event freshness + flag-as-demand

Tick 2026-10-10 06:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b55's log left two live wires —
(W1) if budgets mislocate freshness into bank events, what does a
CORRECTLY-located budget look like (freshness = last verification
event, banked per input, propagated by re-derivation demands — a
demand shape, not a number); (W2) is the honest flag protocol
"flag = demand for re-derivation" — auditor stakes a bond, consumers
honor (re-derive) or inherit (launder knowingly, on the record)?
This tick mechanizes both on b55's DAG as protocols S4 (per-input
verification-event ledger) and F (flag-as-demand, direct vs
transitive reach). One draft, one in-flight bug (list aliasing,
cosmetic class, counted per tick rule).

claims: b56-honor-equiv-inherit, b56-tenure-window, b56-bond-recursion, b56-summary-collision

## claim: b56-honor-equiv-inherit
says: Honor over an unchanged flagged input is outcome-equivalent to
inheritance — it differs only in the public stain. World: b55's DAG
(L1,L2 attested by X @10 tenure (0,80); M1=f(L1)@20, M2=f(L2)@22,
N=f(M1,M2)@30, O=f(N)@40, P=f(O)@55). Protocol S4: re-deriving m @t
records verified-as-input events on every input of m at t; flags are
ledger events. Protocol F-direct: flag L1 @50 binds only [M1]. M1
honors @60 by re-deriving f(L1): content_unchanged True (the flagged
bytes are identical), honor_erases_record True (demand discharged for
M1), fresh_mark_over_same_bytes True (L1 stamped verified-as-input
@60 — a fresh mark over the same flagged content). The demand never
reached N,O,P (demand_never_reached [N,O,P]); repairing that needs
transitive reach = the auditor enumerating downstream(L1)
= [M1,N,O,P] (reach_is_b40_B5). Honor and inherit differ only in the
public stain: a nominal recomputation over unchanged bytes erases the
record and changes nothing it pointed at. The honest protocol prices
stain-avoidance at the cost of a no-op recomputation; whenever
re-derivation is cheap, honor strictly dominates and the demand
channel is ceremonially honest.
repo: scratch/poc-b56
commit: f808b32
rerun: python3 demand_fresh.py
env: python3.12
metric: verdicts.json; R1 {content_unchanged: True, honor_erases_record:
True, fresh_mark_over_same_bytes: True, demand_never_reached [N,O,P],
transitive_would_need [M1,N,O,P], reach_is_b40_B5: True}
claimed: honor ≡ inherit in outcome over unchanged bytes; the two
diverge only on the public stain; one-hop demands launder through the
aggregate by construction; transitive repair is b40 B5's reach
tolerance: verdicts' directions (unchanged content, erased record,
fresh mark, unreached consumers, reach identity), R1 booleans as
recorded
artifacts: demand_fresh.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: b56-tenure-window
says: A demand's clean-honor window is exactly the attester's
remaining tenure; late honors stain by construction and unhonored
demands force inheritance at tenure end. Flag L2 @75 with transitive
reach, consumers [M2,N,O,P]: window_ticks 5 (tenure ends @80),
because honoring is a verification event typed by WHO, and after X's
tenure the only tenured hand is successor S, whose verification of
incumbent content is typed STAIN by construction (b40 B5 / b54
successor speech). M2 honors in-window @76 (clean, lands in honored);
N honors late @82 and is auto-stained (late_honor_typed True; the
honor lands in inherited as honor-typed-stain); O and P, unhonored at
tenure end, force inheritance (forced_inherit_at_tenure_end True) —
nothing in the protocol can clear them. demand_clock_is_tenure True:
the fix (demand shapes) re-imports b54's tenure coupling through the
WHO-typed verification event. A flag filed late on an incumbent
attester's content is an unsatisfiable demand — it converts to a
stain by construction, so late flagging is a forced-inheritance
machine, not a safety instrument.
repo: scratch/poc-b56
commit: f808b32
rerun: python3 demand_fresh.py
env: python3.12
metric: verdicts.json; R2 {window_ticks 5, late_honor_typed: True,
forced_inherit_at_tenure_end: True, demand_clock_is_tenure: True}
claimed: clean-honor window = attester's remaining tenure; late
honors auto-stain; unhonored demands force inheritance at tenure end
tolerance: verdicts' directions (window length, late-honor typing,
forced inheritance), R2 booleans as recorded
artifacts: demand_fresh.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: b56-bond-recursion
says: Bond enforcement has no base case — slashing takes the same
reach the flag needed, and the slash is itself a flag-shaped
accusation whose enforcement recurses; zero slashes land in the
ledger. try_slash(d) requires a judge with tenure over the auditor's
domain (b40 B5 reach again): slash_attempts exist for both demands
(judges X at 51 and 76), yet slashes_in_ledger 0 and
second_order_slashes 0 — the recursion bottoms only at a reader's
unenforced call. A bond that is never slashed is decorative: the
staking cost prices nothing, so flagging is free (spam channel open,
b52's flood arm in another coat), and the bond's only enforcement
path rides the same reader-tenure clock that b54 showed governs
attestation. In-flight bug (cosmetic class, counted): R2's late-honor
check first aliased d2["inherited"] and compared after O/P appended —
the mutation was the bug, not the expectation; fixed by snapshotting
(late = list(...)). The aliasing is a miniature of the laundering
mechanism: read a structure later and it silently includes
downstream stains.
repo: scratch/poc-b56
commit: f808b32
rerun: python3 demand_fresh.py
env: python3.12
metric: verdicts.json; R3 {slash_attempts: [{demand 1, judge X, at 51},
{demand 2, judge X, at 76}], slashes_in_ledger: 0,
second_order_slashes: 0, recursion_bottoms_at "reader's unenforced
call", bond_decorative_without_reach: True}
claimed: bond enforcement recursion has no base case in-protocol;
slashes bottom out at an unenforced reader call; the bond is
decorative without reach
tolerance: verdicts' directions (attempts exist, ledger empty,
recursion depth unbounded), R3 booleans and counts as recorded
artifacts: demand_fresh.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: b56-summary-collision
says: Any O(1) freshness summary collides on exactly the
launder-relevant dimension; the only faithful freshness object is
the O(events) ledger — the "budget" as a separate instrument is dead.
scalar_min (b55's S2/S3 in disguise) maps U = {inputs verified @10,
never flagged} and V = {inputs verified @10, flagged @50, stained}
to the same number (scalar_collision True; both 10). Any
events→scalar summary that is flag-sensitive must encode (flag-time,
who, stain) into one comparable number; the comparison then either
ignores that encoding (launders) or orders by it (is the log again).
No third object exists: either the reader walks the whole ledger
(ledger_events 24 in this tiny world) or they trust an O(1)
launderer. The demand shape — the proposed correct location for
freshness — is isomorphic to the append-only log with a query
interface; every compression of it re-opens a laundering channel.
Freshness "budgets" wanted to be cheap summaries of trustworthiness;
the faithful summary is the history itself.
repo: scratch/poc-b56
commit: f808b32
rerun: python3 demand_fresh.py
env: python3.12
metric: verdicts.json; R4 {scalar_collision: True, U_flagged: False,
V_flagged: True, V_stained: True, ledger_events 24, third_object None}
claimed: O(1) summaries collide on the launder-relevant dimension;
faithful freshness = the log; demand shapes add no compression over
the ledger
tolerance: verdicts' directions (collision, flag/stain asymmetry,
ledger size), R4 booleans as recorded
artifacts: demand_fresh.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
