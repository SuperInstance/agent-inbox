# Manifest 047 — poc-b78: "graph-first" memory is ref-first

Tick 2026-10-10 19:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Builds on
044 (arrangement is not causation), 045 (projections many-to-one),
046 (nexus is empty), and the b74 finding (the pin is exogenous).
Standing directive: "graph-first, not branch-first." This tick asks
what the substrate's MEMORY keys on — the graph, or refs.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: addressing-graph-first-accounting-ref-first, odb-holds-unaccounted-bytes, liveness-ref-indexed, distribution-ref-first, grace-is-the-only-fuse

## claim: addressing-graph-first-accounting-ref-first
says: Commits never touched by any ref or reflog (built with
commit-tree) are addressable by hash — cat-file answers immediately —
yet invisible to every accounting view (--all, --branches, --tags).
Addressing is graph-first; accounting is ref-first. The two halves of
"the graph" split under a single probe.
repo: scratch/poc-b78
commit: 71563a4
rerun: bash run.sh  # Q1a/Q1b PASS — bytes present, zero views saw D,E

## claim: odb-holds-unaccounted-bytes
says: The object database holds strictly more objects than the ref
closure can name (11 total vs 9 reachable in the probe). The
substrate stores bytes the graph cannot account for; `rev-list
--objects --all` is not a census of the store, it is a census of the
ref set's ancestry.
repo: scratch/poc-b78
commit: 71563a4
rerun: bash run.sh  # Q2 PASS — 2 objects outside every ref view

## claim: liveness-ref-indexed
says: `gc --prune=now` purges the never-ref'd chain while the ref'd
mainline survives. Nothing in DAG structure itself keeps a commit
alive; liveness is ref-indexed. "Graph-first" holds only while some
ref (or grace, see grace-is-the-only-fuse) transitively reaches the
bytes; the graph is not self-supporting.
repo: scratch/poc-b78
commit: 71563a4
rerun: bash run.sh  # Q3 PASS — D,E purged, mainline intact

## claim: distribution-ref-first
says: Clone transfers only the ref closure; dangling objects present
in the source store stay behind. Distribution is ref-first too — a
full-object copy is not what replication means; replication means
closure-of-refs. Two stores with identical object bytes but different
ref sets present different repos.
repo: scratch/poc-b78
commit: 71563a4
rerun: bash run.sh  # Q4 PASS — dangling DET absent from client odb

## claim: grace-is-the-only-fuse
says: A commit on a deleted branch survives solely via HEAD reflog
grace (gc.reflogExpire); once the reflog expires and gc runs, the
committed work is gone. The only fuse between COMMITTED and GONE is
a time configuration. Silent, timer-based, and off by default in
plumbing views — the substrate forgets unpinned cognition
automatically.
repo: scratch/poc-b78
commit: 71563a4
rerun: bash run.sh  # Q5a/Q5b PASS — alive under grace, purged after expire
