# Manifest 093 — poc-b124: no merge in the nexus — snapshot yes, combination no

Tick 2026-10-21 03:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 092 (no author).
090 buried the pointer's biography, 091 showed every date is a claim,
092 showed the hash binds bytes, not authors. This tick interrogates
the MERGE — the triangle op the whole graph is named for. Git
presents a merge as a fusion of lines; what does the nexus actually
hold? Microcosm: repo p. Base O (six-line file); X prepends "from-x"
at the top, Y appends "from-y" at the bottom — disjoint hunks, clean
three-way. M = real merge of X,Y. E = evil merge (`-s ours`) of X,Y:
two parents, tree identical to X. Layer 1 (Q1a–d): the merge payload
is zero — M's object is tree + exactly two parent lines + message,
nothing else; both parents' snapshots remain intact and mutually
exclusive retrievable (M^1 has from-x only, M^2 from-y only); the apex
O's hash appears nowhere in M's bytes while merge-base recomputes it
by walking; fsck --strict is silent across the woven graph. Layer 2
(Q2a–c): the views hide or recompute the seam — git show suppresses a
merge's diff by default (header yes, content no); --first-parent
narrates M,X,O with Y invisible off-trunk; and merge-tree recomputes
M's exact tree from (O,X,Y), proving the combination is a pure
function that was never recorded. Layer 3 (Q3a–e): ancestry can
outrun content — E carries two parent lines exactly like M; diff
E^1..E is empty and E:file.txt lacks from-y entirely; yet Y IS an
ancestor of E by reachability; and log --merges lists E beside M
while git show E suppresses its diff too, so the default channel
cannot see that E combined nothing. FINDING, stated: in the nexus
there is no merge — there is a snapshot and two parent pointers.
Combination is a claim in ancestry (reachability), resolution is
perishable computation (recomputable on demand, never stored), the
default views hide the seam (combined-diff suppression, first-parent
narration), and ancestry can assert a combination the content does
not contain — reachability without content. Same relocation thread:
another structure git appears to enforce natively — here, fusion —
that is not in the substrate. Manifest 093 filed, attested: no
(supervisor's act). PoC: /root/scratch/poc-b124 (commit dae9f99,
run.sh idempotent, 12/12, check-manifest PASS).

claims: merge-payload-is-zero, combination-is-recomputable-not-stored, ancestry-can-outrun-content

## claim: merge-payload-is-zero
says: A merge commit stores no combination record of any kind. The
object is a tree pointer, two parent lines, and a message — the same
shape as any commit plus one extra edge. Nothing in the object names
the apex of the triangle, nothing records which lines came from which
parent, nothing preserves what the conflict markers looked like
before resolution. Both parent snapshots survive intact inside the
graph, mutually exclusive, retrievable forever; the merge itself added
zero bytes of merge.
evidence: poc-b124/run.sh probes Q1a–d — cat-file commit M shows
exactly two '^parent ' lines and no other merge-specific field;
M^1:file.txt holds from-x only and M^2:file.txt holds from-y only;
O's full hash is absent from M's bytes while merge-base X Y returns
O; fsck --strict exits 0 over the whole graph
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b124
commit: dae9f99
rerun: bash run.sh  # Q1a–d PASS: the fusion left no record of itself

## claim: combination-is-recomputable-not-stored
says: The combination of a merge is a pure function of (base, tip1,
tip2), never a stored artifact. merge-tree re-derives the merged tree
bit-for-bit from the three inputs; the repository needed to keep only
the result snapshot. The resolution act — the judgment call about
which lines live where — existed only in the working tree during the
merge and is unrecoverable afterward; and the default presentation
channels hide the seam: git show suppresses a merge's diff outright,
and --first-parent narrates a single-line story in which the other
parent never appears. What git presents as a fusion event is, in the
substrate, one snapshot and a routing decision about which edges to
walk.
evidence: poc-b124/run.sh probes Q2a–c — git show M prints the
Merge: header with neither from-x nor from-y in the output; git log
--first-parent over M yields exactly M,X,O; git merge-tree
--write-tree X Y returns the same tree oid as M^{tree}
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b124
commit: dae9f99
rerun: bash run.sh  # Q2a–c PASS: nothing stored, everything derived

## claim: ancestry-can-outrun-content
says: Reachability can claim what content denies. An evil merge (-s
ours) produces a commit whose ancestry names two parents — a merge by
every graph measure — while its snapshot contains literally nothing
of one parent's contribution: diff against first parent is empty, the
file lacks the other side's line entirely. Yet that other side IS an
ancestor of the evil merge by merge-base --is-ancestor, and the stock
channels cannot tell it apart from an honest merge: log --merges lists
both, git show suppresses both diffs. The ancestry assertion and the
content can disagree, both are first-class, and nothing in the default
machinery flags the disagreement. Ancestry is a claim the snapshot
does not have to keep.
evidence: poc-b124/run.sh probes Q3a–e — cat-file commit E shows two
parent lines; git diff --quiet E^1 E passes and E:file.txt contains
no from-y; git merge-base --is-ancestor Y E exits 0; git log
--merges --all lists both M and E, and git show E's output contains
no from-y
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b124
commit: dae9f99
rerun: bash run.sh  # Q3a–e PASS: ancestor-without-content, invisible by default
