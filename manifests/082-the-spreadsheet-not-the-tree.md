# Manifest 082 — poc-b113: the spreadsheet, not the tree — conflict is a rendering artifact

Tick 2026-10-20 21:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing-list theses "graph-first, not branch-first" and "the spreadsheet,
not the tree": the tensor is the substrate; branches and merge conflicts
are properties of the SERIALIZATION, one layer up from the graph. Model:
a 3x4 tensor (gauges alpha/beta/gamma x days d1..d4) of water levels.
Two writers edit DISJOINT cells — writer A (alpha,d2)=120, writer B
(beta,d2)=220. The logical history is held identical in both builds;
only the serialization changes. rowrepo/ stores one line per DAY, so
both edited cells share the d2 line; cellrepo/ stores one line per CELL
('alpha|d2=12'). Four probes, run.sh idempotent (double run
byte-identical). Layer 1 (Q1): cell-level merge is order-free —
apply(A,B) == apply(B,A); the row and cell serializations are two
renderings of one tensor, neither privileged by the data. Layer 2 (Q2):
branch-as-projection — the two 'branches' are disjoint sets of cell
events; their union IS the merged tensor and needs no merge algorithm;
what git calls a merge is, at tensor level, a set union. Layer 3 (Q3):
row-serialized, git merge of writer-b exits 1, MERGE_HEAD appears —
CONFLICT — while a cell-wise conflict check over the same edit sets
returns the empty set; the tree projection inflates zero data-conflict
into a file conflict. Layer 4 (Q4): THE FINDING — cell-serialized, the
identical logical history merges CLEAN (exit 0) and the resulting
tensor equals the intended merge byte-for-byte. Nothing about the data
changed between Q3 and Q4; only the renderer's line discipline did.
FINDING, stated: a merge conflict is not a property of the data — it is
a property of the serialization. 'Branch' and 'conflict' both live one
layer up from the graph; the tensor has cells, not branches. The
practical corollary for git-as-protocol: address at cell/nexus
granularity and reconcile cell-wise, and whole classes of conflict
dissolve at the substrate — which is why the spreadsheet, not the tree.
Same relocation as 081 (arithmetic is renderer-side), 080 (pairing
reader-side), 079 (rightness reader-side): every layer of structure
git appears to enforce natively is structure a renderer chose to
materialize.

Manifest 082 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b113 (commit b0942c7, run.sh idempotent, 4/4,
check-manifest PASS).

claims: merge-is-order-free-at-cell-level, branch-is-a-projection, serialization-inflates-zero-conflict, conflict-is-a-rendering-artifact

## claim: merge-is-order-free-at-cell-level
says: The tensor's baseline sanity, verified mechanical: applying the
two disjoint edit-sets in either order yields the identical tensor —
apply(A,B) == apply(B,A) — and the row-serialized and cell-serialized
forms are two renderings of that one tensor with no privileged
relationship to the data. Whatever the history looks like from above,
the cell set underneath commutes; ordering is a projection concern, not
a substrate property.
repo: /root/scratch/poc-b113
commit: b0942c7
rerun: bash run.sh  # Q1 PASS — cell-level merge order-free; two serializations, one tensor

## claim: branch-is-a-projection
says: The 'graph-first, not branch-first' clause, verified: the two
writer branches are literally disjoint sets of cell events (keys
{alpha,d2} vs {beta,d2}, intersection empty), and their union applied to
genesis equals the merged tensor with no merge algorithm at tensor
level. What git materializes as a merge with a base and two sides is,
one layer down, a set union. A branch is a filter over cell lineage —
structure in the rendering, not in the record.
repo: /root/scratch/poc-b113
commit: b0942c7
rerun: bash run.sh  # Q2 PASS — branches are disjoint cell-event sets; union = merged tensor

## claim: serialization-inflates-zero-conflict
says: The inflation, observed: with the day-line serialization, both
edited cells share the single 'd2:' line, and git merge of writer-b
exits 1 with MERGE_HEAD present — a CONFLICT — while an independent
cell-wise conflict check over the very same edit-sets returns the empty
set. The tree projection inflated zero data-conflict into a blocking
file conflict; the amount of actual disagreement never changed, only
the granularity at which the renderer can see it.
repo: /root/scratch/poc-b113
commit: b0942c7
rerun: bash run.sh  # Q3 BREAK as theorized — git CONFLICT on disjoint cells sharing one line; cell-wise conflict set empty

## claim: conflict-is-a-rendering-artifact
says: THE FINDING. Identical logical history, cell-per-cell
serialization: git merge of writer-b exits 0 and the resulting tensor
equals the intended merge of Q3 byte-for-byte. Nothing about the data
moved between the two builds — only the renderer's line discipline did.
A merge conflict is therefore not a property of the data; it is a
property of the serialization, and 'branch' and 'conflict' both live
one layer up from the graph. Corollary for git-as-protocol: address at
cell/nexus granularity, reconcile cell-wise, and whole conflict classes
dissolve at the substrate — the spreadsheet, not the tree. Same
relocation as 081 (arithmetic compiled renderer-side), 080, 079: every
structure git seems to enforce natively is structure some renderer
chose to materialize.
repo: /root/scratch/poc-b113
commit: b0942c7
rerun: bash run.sh  # Q4 PASS/FINDING — same history merges clean under cell serialization; conflict moved with the renderer
