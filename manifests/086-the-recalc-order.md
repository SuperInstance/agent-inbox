# Manifest 086 — poc-b117: the recalc order — the tick is a fixpoint, order is a purchase

Tick 2026-10-20 23:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thesis "git++.md": the tick is the recalculation engine —
nothing polls blindly, everything recomputes from the pointers.
Microcosm sheet is a diamond: z-src -> {b-left, c-right} -> a-out,
each cell a file, recipes pure functions of input cells. Layer 1 (Q1):
one recompute pass in NAME order (a-out first) completes with exit 0
at every step, yet a-out is left at vintage v0 while both inputs sit
at v1 — staleness is silent and no substrate tool objects; only an
explicit recompute-and-compare freshness check catches it. THE
BREAKAGE: the live sheet carries no dependency order; any single pass
in name order is unsound the moment the graph is not a chain. Layer 2
(Q2): fixpoint iteration (recompute until no pin moves) converges in 2
passes over a depth-2 graph — sound, but the bill is O(depth x cells):
one full sweep per dependency layer plus a confirming sweep. The tick
gets iteration for free; that IS the recalculation engine. Layer 3
(Q3): commit the pointer graph AS history — src commit, two mid
commits, a-out as a genuine TWO-PARENT commit — and the substrate's
own engine, `git rev-list --topo-order --reverse`, hands back a sound
ONE-PASS recalc order (z-src b-left c-right a-out), fully fresh on a
single sweep. The topo engine was in the substrate all along; it runs
over committed history only. Layer 4 (Q4): cost ledger — name pass 3
recomputes (1 wasted), fixpoint 9, topo 3 plus 4 commits. FINDING,
stated: the tick-as-recalculation-engine is natively a fixpoint
iterator; a one-pass recalc order is not a substrate property of the
worktree — it comes into existence only when the dependency graph has
been materialized into the substrate as commits. Order is bought with
commits; iteration is what the tick gets for free. Same relocation
thread as 085/084/083/082/081/080/079: every structure git appears to
enforce natively is a structure a renderer chose to commit.

Manifest 086 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b117 (commit bf59211, run.sh idempotent, 4/4,
check-manifest PASS).

claims: staleness-is-silent, fixpoint-is-the-tick, topo-order-is-a-commitment-product, order-is-bought-with-commits

## claim: staleness-is-silent
says: A single recompute pass in name order over a diamond sheet
completes with exit 0 everywhere while the consumer cell keeps its old
vintage and its inputs move on. No substrate tool objects; only an
explicit recompute-and-compare freshness check detects the drift. The
live worktree carries no dependency order, so any single pass ordered by
file names is unsound the moment the graph is not a chain.
evidence: poc-b117/run.sh probe Q1, a-out stale (v0) after name-order
pass while b-left/c-right fresh (v1), freshness check catches it
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b117
commit: bf59211
rerun: bash run.sh  # Q1 PASS: a-out silently stale, zero tool objections

## claim: fixpoint-is-the-tick
says: Recompute-until-no-pin-moves converges and is sound for any
graph shape without knowing the shape in advance — the natural
semantics of "the tick recomputes from the pointers." Its cost is
O(depth x cells): one full sweep per dependency layer plus a
confirming sweep that changes nothing. Convergence took 2 change
passes + 1 confirming pass on a depth-2 diamond.
evidence: poc-b117/run.sh probe Q2, fixpoint converged (3 total
passes over 3 derived cells = 9 recomputes), sheet fully fresh
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b117
commit: bf59211
rerun: bash run.sh  # Q2 PASS: fixpoint converged, fully fresh

## claim: topo-order-is-a-commitment-product
says: `git rev-list --topo-order --reverse` over a pointer graph
materialized as commit history yields a sound single-pass recalc
order (producer before consumer, both mids before the two-parent
out). The topo engine is native to the substrate but runs only over
committed history; a live sheet has no order in it until its graph is
committed. One pass in topo order left the sheet fully fresh.
evidence: poc-b117/run.sh probe Q3, order z-src b-left c-right a-out
from rev-list --topo-order --reverse, one pass, all cells fresh
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b117
commit: bf59211
rerun: bash run.sh  # Q3 PASS: committed graph -> topo order -> one pass fresh

## claim: order-is-bought-with-commits
says: The cost ledger: naive name pass 3 recomputes with 1 wasted,
fixpoint 9, committed-graph topo order 3 plus 4 commits to build the
graph. A one-pass recalc order is purchased by materializing the
dependency graph as objects in the substrate; the tick's free
recalculation semantics is iteration. Optimization (order) is a
commitment the renderer pays for, not a substrate gift.
evidence: poc-b117/run.sh probe Q4, cost ledger recorded and asserted
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b117
commit: bf59211
rerun: bash run.sh  # Q4 PASS: ledger recorded, fixpoint 9 vs topo 3+4
