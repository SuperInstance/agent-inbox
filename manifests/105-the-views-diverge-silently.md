# Manifest 105 — poc-b136: the views diverge silently — two faithful projections, one tensor, zero arbiters

Tick 2026-10-21 09:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, tensor-first leg (next link after manifest 104's
library and 101's spreadsheet). One nexus, one tensor (a sheet: rows
with values, evolving by recalcs), two projections built from the same
objects — view A, the row-tree (`sheet` branch: three recalcs, each a
commit materializing one row file `name:value`); view B, a ledger
(orphan `ledger` branch: `ledger.txt` restating each recalc, every
commit message pinning its source hash `view-B src <hash>`). Two events
are then forced: the drop (two commits whose `rows` subtrees hash
identically while one adds `meta/r1.tag` — a dimension the projection
never writes) and the fork (`git rebase --onto C1 C2 sheet` — recalc 2
dropped from view A; view B untouched). Instruments: ls-tree, show,
rev-parse, rev-list, merge-base --is-ancestor, rebase, reflog expire,
gc --prune=now, fsck --strict, and a hand-rolled cross-view checker.
14 probes.
Layer 1 (Q1a–c): faithfulness, pre-fork. Both views state the same
tensor in their own dialects; the cross-view checker (every hash pinned
by the ledger must be an ancestor of the sheet tip) counts zero drift.
Layer 2 (Q2a–c): the drop. `D1:rows == D2:rows` while the tensors
differ — the banked hash certifies the map's output, not the tensor,
and the dropped dimension leaves no trace anywhere in the projection.
Layer 3 (Q3a–f): the fork. View A self-consistent after the drop
(Q3a); view B self-consistent, sentences unchanged (Q3b); the two in
contradiction — the pinned source is no longer in view A's ancestry
(Q3c), the line-2 claim matches no state reachable from view A (Q3d),
and the dropped story is still materially possessed (Q3e): the
disagreement is material, not an absence. The graph's own surveyor
reports no defect (Q3f): fsck checks object integrity, and no object
states the cross-view invariant.
Layer 4 (Q4a–b): where the invariant lives. The external checker
counts drift = 2 — the dropped source AND the rewritten tip (Q4a):
hash-pins break on any rewrite, not only on removals. After reflog
expiry and gc --prune=now the dropped object is gone while the ledger
still names it (Q4b): drift decays into a dead reference, and still
nothing in the graph says the two views were once one history.
FINDING, stated: every projection is a lossy map, and the loss is
recorded nowhere (Q2). Views that are each self-consistent can
contradict each other while the disagreement lives in no object —
material pre-gc (Q3e), a dead reference post-gc (Q4b), invisible to
the graph's own surveyor at all times (Q3f) — because no object states
the cross-view invariant. And hash-pinned cross-view references are
brittle to any rewrite: one rebase that drops a middle recalc also
rewrites the tip the ledger pinned, so the honest drift count is 2
where intuition expects 1 (Q4a). A protocol of views must bank
cross-view invariants as first-class content — committed,
content-addressed, surveyed — or the contradiction is real and
invisible until something external goes looking.
Manifest 105 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b136 (commit 2a4b302, run.sh idempotent, 14/14,
check-manifest PASS).

claims: every-projection-is-a-lossy-map, views-diverge-silently, hash-pins-break-on-any-rewrite

## claim: every-projection-is-a-lossy-map
says: A projection's banked hash certifies the map's output, not the
tensor. Two tensors that differ in a dimension the projection never
writes hash to the identical projected subtree; the dropped dimension
leaves no trace in the projection, in the object database, or in any
surveyor's report — the loss is metadata that lives nowhere. Whatever
the map declined to see is unrecorded, so a banked projection hash is
strictly a claim about the map, silently coarser than the tensor it
stands for.
evidence: poc-b136/run.sh probes Q2a–c — D2 adds meta/r1.tag over D1
yet `git rev-parse D1:rows` equals `git rev-parse D2:rows`; ls-tree of
that shared rows tree lists exactly r1,r2,r3 with no meta entry; the
full trees D1^{tree} and D2^{tree} differ, so the tensor difference
survives only in the unbanked view
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b136
commit: 2a4b302
rerun: bash run.sh  # Q2a–c PASS: identical banked hash for a strictly larger tensor; no trace of the drop

## claim: views-diverge-silently
says: Two views that are each self-consistent can contradict each other
while the disagreement lives in no object. After a history rewrite
strands one view, the views agree with themselves and disagree with
each other; the dropped story is still materially possessed, so the
contradiction is not an absence; and the graph's own surveyor reports
no defect at any point, because no object states the cross-view
invariant. Contradiction between faithful projections is real,
material, and invisible to the substrate.
evidence: poc-b136/run.sh probes Q3a–f — post-rebase sheet is
self-consistent (r1,r3; 2 commits; r3 content intact) and ledger is
self-consistent (3 lines, 3 commits, sentences unchanged), yet the
ledger's pinned source C2 is not an ancestor of the sheet tip and its
line-2 claim (r2=20) matches no tree reachable from sheet; C2 still
cat-files as commit (possessed); fsck --strict prints zero error/fatal
lines
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b136
commit: 2a4b302
rerun: bash run.sh  # Q3a–f PASS: both views self-consistent, cross-view contradiction, surveyor silent

## claim: hash-pins-break-on-any-rewrite
says: Cross-view references pinned by hash break under any history
rewrite, not only under removals. A rebase that drops a middle commit
also rewrites every later commit's hash, so the honest drift count
against a hash-pinning view includes the rewritten tip — one human
intent ("drop recalc 2") produces two protocol violations (dropped
source, rewritten tip). And once the unreachable objects are pruned,
the drift decays into dead references while the pinning view's
sentences persist, still naming hashes that exist nowhere.
evidence: poc-b136/run.sh probes Q4a–b — the cross-view checker counts
drift=2 after the single rebase (C2 absent from ancestry AND C3
rewritten to C3'); after `git branch -D full; git reflog expire
--expire=now --all; git gc --prune=now`, `git cat-file -t $C2` fails
while `git log --format=%s ledger` line 2 still reads "view-B src $C2"
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b136
commit: 2a4b302
rerun: bash run.sh  # Q4a–b PASS: drift=2 on one rebase; gc decays the dropped pin into a dead reference
