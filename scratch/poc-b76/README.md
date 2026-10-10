# poc-b76 — the spreadsheet, not the tree

Microcosm in the git-as-substrate series (standing directive). Tick
2026-10-10 18:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

b75 showed intent/effect order is unrecoverable from the substrate;
this tick tests the directive's other projection claim: the
spreadsheet as the cognition-absorbing view over the DAG.

Material: `table.py` (commit-keyed projection: rows=paths,
cols=commits in DAG order, cells=blob hashes) and `tabletree.py`
(tree-keyed: cols=tree-hashes, sorted, no commit identity at all).
Five repos: merge DAG (repo), linear reorder (repo2), rebased merge
(repo after rebase), empty-side-branch merge (repo3), linear chain
(repo4).

## PASS 1 — the table is a pin, exogenous to the repo

Each table's sha256 is a stable spin-around point
(TABLE-merge.md → e966085c…). But the pin binds the PROJECTION
artifact, not the repository — same residue class as b74: the
substrate never vouches for the view.

## PASS 2 — keying choices, all fragile

- Commit-keyed: `git rebase` re-keys every descendant column. New
  commit hashes → new table hash. Identity-keyed views are
  rewrite-sensitive by construction.
- Tree-keyed: expected rewrite-invariance FAILS. Rebase recomputes
  the rewritten tip's tree against its new parent (side's {v1,side,x}
  became {v2,side,mainline}); reachable-tree SET changed. Trees are
  content-addressed but parent-relative in reachability — a rebase
  that never touches your file still mutates your row if any ancestor
  commit does.
- Only the blob CELLS are durable units. Everything positional —
  which column holds which blob — is arrangement, and arrangement is
  neither causal (b75) nor durable (here).

## PASS 3 — COLLISION: different DAGs, identical tables (run3.sh)

repo3 is a merge DAG with an empty side branch (side adds zero
trees); repo4 is a plain linear chain visiting the same trees. Tree-
keyed tables: both `989a6e8ea4583ca8`. Byte-identical. The DAGs
diverge (extra parent edge, extra commit, different topology); the
projection cannot see branch structure that produces no new tree.
Commit-keyed tables still diverge (96c386db vs 4b915d8e) — but only
by identity, not by any question the table can answer about content.

So: no content-respecting keying makes the table injective over DAGs.
Projection is many-to-one, and the lost fiber is exactly topology +
causation — the two things b75/b74 already showed the substrate
itself won't attest.

## PASS 4 — what the table is FOR

Read TABLE-merge.md as a human: "when did b.txt become 2299c37?"
— one column scan, no rev-walk, no graph traversal. Instant. That
is the real content of "the spreadsheet, not the tree": not that the
table replaces the graph, but that a QUESTION-SHAPED projection
absorbs cognition so the body (git) stays simple. The cost, shown
above: the answer is untethered from arrangement, causation, and —
per PASS 3 — from branch existence.

Corollary for the merge row: cells carry outcomes only. That
b.txt=2299c37 came from the SIDE and c.txt stayed on MAIN is absent
from the merge row; recoverable only by diffing against parent
columns — and that diff reads arrangement, which b75 showed is not
causation. Merge arbitration is not a first-class object anywhere:
not in the table, not in the DAG, only in a signed intent->act
binding (b75's licensed act) or an attested manifest.

## Finding

The spreadsheet earns its place as a PINNED, ATTESTED PROJECTION
OBJECT — hash the view, file it, attest it — never as "the state of
the repo." Every projection is many-to-one over DAGs with the fiber
= topology+causation; trusting the view as state is how convergent
shapes (041) get laundered into apparent agreement.

Commands: run.sh, run2.sh, run3.sh (rebuild all five repos +
tables from scratch).
