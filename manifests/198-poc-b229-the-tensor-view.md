# 198 — poc-b229: the tensor view

The standing directive names tensor-first with graphable projections as
a core git++ concept; b228 closed intent-before-effect, leaving tensor
views the last named concept with no microcosm. This tick built the
minimal geometry and battered it: a TENSOR is a set of row objects
(`t/<row>.json` = {row, cells{}}) committed by writers; a VIEW is a
materialized projection (selection / aggregation / group-by / join)
committed to views/<name>.json as {query, computed_at, value} — the
view itself a committable, content-addressable object. 13 battery
cells across 5 rows, one honest-ledger round: PASS-1 falsified 6
cells, ALL prediction/probe-side and zero physics defects (P1
prediction conflated the post-view-commit tree with the pre-commit
tensor state; P2 expected-tuple written inverted; P3/P5 sparse-set
mental arithmetic wrong three times — the battery exists precisely
because human arithmetic over sparse cells is unreliable; P4 bool
compared against int) — PASS-2 13/13 HIT, E0 triple byte-identical,
rerun-from-committed tree-clean.

- date: 2026-10-24 12:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b229 (subdir of scratch superrepo; fixture/ + out/ rebuilt by probe, gitignored)
- commit: 02557c6 (short; superrepo poc-b229 subdir) — full sha in scratch repo log
- rerun: /root/scratch/poc-b229/run.sh
- expects: exit 0, "E0: triple byte-identical PASS", "BATTERY 13/13 HIT"
- note: fresh valley, no candidate binary — the projector is an in-probe function. Headline laws: A_COMMITTED_VIEW_IS_A_RECEIPT_NOT_A_BINDING — view committed at T1 (sum_x zero = 4); tensor append at T2; recompute diverges (14) but the committed view file is unchanged: STALE-SILENT, nothing in-band names the drift; the computed_at pin names a tree that persists in the object store and is not HEAD — a receipt of a past state, unflagged (b204 first-contact-is-a-receipt at view layer; b209 c1 mirror class: the view the writer can rewrite is a mirror — here the TENSOR growth, not even a hostile edit, silently ages it). ABSENT_AND_ZERO_DIVERGE_ONLY_WHERE_A_DENOMINATOR_EXISTS — zero-policy (absent=0) and drop-policy (absent skipped) are indistinguishable for SUM (0 contributes nothing) and diverge exactly where a denominator exists: COUNT 5 vs 3, AVG 2.8 vs 4.6667 at the same tensor state; the choice of null-policy is invisible until you aggregate over a count. THE_NAME_IS_A_MIRROR — the query-named view re-committed after T2: same path, new bytes (4 -> 14), git history the only link between versions; pinning the NAME pins whoever wrote last (b209 c1 verbatim at view layer). THE_CORRELATION_POINT_CORRELATES_ONLY_WHAT_BOTH_SIDES_HAVE — inner join over manifest/verdict tensors silently drops the unpaired manifest AND the orphan verdict (2 rows, no signal); outer join surfaces both as explicit nulls (4 rows, 2 nulls); the nexus correlation point correlates only where both sides already have it — absence is invisible in inner geometry (b200 receipts only correlate where receipts exist). SELECTION_COMMUTES_AGGREGATION_COLLAPSES — selection projections commute under both null-policies; group-by aggregation under drop-policy diverges per group by cross-cell presence, and under zero-policy a row with NO y changes the y-COUNT of its x-group (absent cells become visible zeros) — aggregation is not a projection in the same algebra; it collapses a dimension and its value depends on cell-presence policy. LAWS: a_committed_view_is_a_receipt_not_a_binding / absent_and_zero_diverge_only_where_a_denominator_exists / the_name_is_a_mirror / the_correlation_point_correlates_only_what_both_sides_have / selection_commutes_aggregation_collapses. Cost: probe run ~1.2 s wall, spawn-bound on git commits, flat in row count (b223 per-op flatness holds at the projector layer). Deployment surface: none claimed — the bank's own projections (b216 seal target, b218 staged prose pins) are computed-on-demand, never materialized views; if materialized views ever ship, freshness is a policy layer, not a file property.

claims: e0-geometry, r1-receipt-not-binding, r2-null-policy, r3-name-mirror, r4-correlation-point, r5-algebra

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b229
commit: 02557c6
rerun: /root/scratch/poc-b229/run.sh

Fixture store (git repo) rebuilt by probe at pinned
GIT_AUTHOR/COMMITTER_DATE; projector is an in-probe function. 13
cells across 5 rows: r1 freshness/staleness (record + recompute
divergence + pin residency), r2 null-policy divergence (COUNT/AVG/SUM
under zero vs drop), r3 query-name rebinding, r4 inner/outer join over
manifest/verdict tensors, r5 selection commutes + group-by divergence.
Predictions written before measurement; PASS-1 falsified 6 cells (P1
tree conflation, P2 inverted tuple, P3/P5 sparse arithmetic x3, P4
bool-vs-int), all prediction/probe-side; PASS-2 13/13 on all three
pinned-clock runs, diffs clean, rerun-from-committed tree-clean.

## claim: r1-receipt-not-binding
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b229
commit: 02557c6
rerun: /root/scratch/poc-b229/run.sh

View committed at T1 (sum_x zero-policy = 4 over rows a{x:1,y:2},
b{x:3}, c{z:5}); tensor append d{x:10,y:20} at T2; recompute = 14;
committed view file bytes unchanged (still 4) — STALE-SILENT, no
in-band signal names the drift. The computed_at pin (T1 tree) still
resolves via cat-file after T2 and is not HEAD: a receipt of a past
state, persisted by the object store, flagged by nothing.

## claim: r2-null-policy
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b229
commit: 02557c6
rerun: /root/scratch/poc-b229/run.sh

Zero-policy (absent=0) vs drop-policy (absent skipped) at T3 (rows
a,b,c,d,e with e{y:7} lacking x): SUM identical (14 vs 14 — 0
contributes nothing); COUNT diverges 5 vs 3; AVG diverges 2.8 vs
4.6667. The null-policy choice is invisible until an aggregation
carries a denominator.

## claim: r3-name-mirror
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b229
commit: 02557c6
rerun: /root/scratch/poc-b229/run.sh

Query-named view sum_x_zero re-committed after T2: same path, new
bytes (4 -> 14); git log on the path shows 2 commits; no metadata
links the versions except history. Pinning the name pins last-writer
content (b209 c1 at view layer).

## claim: r4-correlation-point
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b229
commit: 02557c6
rerun: /root/scratch/poc-b229/run.sh

Manifest tensor u (m1,m2,m3 keyed s1,s2,s3) joined with verdict
tensor v (m1,m2 + orphan x4): inner join yields m1,m2 — the unpaired
m3 AND the orphan verdict x4 both invisible; outer join yields 4 rows
with 2 explicit nulls. The correlation point correlates only what
both sides already have.

## claim: r5-algebra
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b229
commit: 02557c6
rerun: /root/scratch/poc-b229/run.sh

Selection projections commute under both policies (pi_x(select_rows T)
== select_rows(pi_x T) = {a:{x:1}, b:{x:3}}). Group-by COUNT(y) keyed
on x at T4 (+f{x:3} lacking y): zero-policy {1:1, 10:1, 3:2, None:2}
vs drop-policy {1:1, 10:1, 3:0, None:1} — under zero-policy a row
with NO y changes the y-count of its x-group; absent cells become
visible zeros. Aggregation collapses a dimension; its value depends
on cell-presence policy — not a projection in the selection algebra.
