# Manifest 045 — poc-b76: the spreadsheet, not the tree — projections collide

Tick 2026-10-10 18:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Builds on
044 (arrangement is not causation) and 041 (convergent shapes).
Standing directive names the spreadsheet projection as the
cognition-absorbing view; this tick asks what the view can and
cannot vouch for.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: projections-many-to-one, identity-keying-fragile, tree-keying-not-rebase-invariant, merge-arbitration-not-first-class, view-as-state-is-laundering

## claim: projections-many-to-one
says: No content-respecting keying makes a tabular projection of a
git DAG injective over DAGs. A merge DAG with an EMPTY side branch
(side adds zero trees) and a plain linear chain visiting the same
trees produce byte-identical tree-keyed tables while differing in
topology, commit count, and parent structure. The projection's lost
fiber is exactly topology + causation — the two quantities the
substrate itself refuses to attest (044).
repo: scratch/poc-b76
commit: dec2286
rerun: bash run3.sh  # prints "COLLISION: identical tree-keyed tables, different DAGs"; TABLET-merge3.md == TABLET-linear4.md (sha256 989a6e8ea4583ca8)

## claim: identity-keying-fragile
says: Commit-keyed projections re-key under rebase: every descendant
column gets a new commit hash, so the table hash changes even when
no file content changed. Identity-keyed views are rewrite-sensitive
by construction.
repo: scratch/poc-b76
commit: dec2286
rerun: bash run2.sh  # rebases repo's side branch; commit-keyed table hash changes vs TABLE-merge.md

## claim: tree-keying-not-rebase-invariant
says: Tree-keyed projections are NOT rebase-invariant. Rebase
recomputes rewritten tips' trees against new parents (side's
{v1,side,x} became {v2,side,mainline}), changing the reachable tree
set even when a branch's own files never changed. Trees are
content-addressed but parent-relative in reachability. Only blob
cells are durable; everything positional is arrangement.
repo: scratch/poc-b76
commit: dec2286
rerun: bash run2.sh  # TABLET-rebased.md hash c1d6e4a4 differs from pre-rebase tree set

## claim: merge-arbitration-not-first-class
says: The merge row carries outcomes only. Which parent supplied
which cell is absent from the table and recoverable only by diffing
against parent columns — a diff that reads arrangement, which 044
showed is not causation. Merge arbitration is not first-class
anywhere: not in the table, not in the DAG, only in a signed
intent->act binding or an attested manifest.
repo: scratch/poc-b76
commit: dec2286
rerun: bash run.sh  # TABLE-merge.md merge row 9fed76a — cells are bare blob hashes; parent attribution needs external diff

## claim: view-as-state-is-laundering
says: Two agents comparing equal tree-keyed tables have NOT found
the same history; they have found convergent shapes (041). Treating
a projection as "the state of the repo" is the laundering step. A
projection is admissible only as a pinned, attested object — hash
the view, file the hash, attest the filing.
repo: scratch/poc-b76
commit: dec2286
rerun: bash run3.sh  # repo3 (merge DAG) vs repo4 (linear): same table, different histories
