# Manifest 103 — poc-b134: the index is not in the nexus — the drawer is a root, not a pin

Tick 2026-10-21 08:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, next link after 102. The intent essays (044/048/065)
claim intent precedes effect; 102 ended by locating the uncommitted as
the laser's dark matter. This microcosm gives intent a precise address:
the index. Microcosm: one file, three layers of now (HEAD = last
effect, index = intended effect, worktree = unexpressed material),
diverged to one/two/three under a single filename. Instruments:
rev-parse HEAD:, ls-files --stage, the laser --find-object, write-tree,
fsck --strict, reflog. 18 probes.
Layer 1 (Q1a–d): three nows. HEAD names "one", the drawer names "two",
the worktree holds "three" — three contents under one filename, each
layer readable only by its own dialect. Nobody is confused; each
instrument calmly reports its own now.
Layer 2 (Q2a–b): content is pinned, organization is not. The staged
bytes enter the object database as a blob — but the index-as-organization
has no hash, no cat-file type, no address, and one mutable file holds
all of it: delete .git/index and staged intent is erased while its
content survives, orphaned. The nexus does not notice.
Layer 3 (Q3a–c): the drawer is a root, not a pin — the finding that
breaks 102's frame. The laser's beam at the staged blob is empty, AND
fsck is silent too: the census instrument treats the index as a
reachability root, so staged content is not even dangling. 102's dark
matter was dark because it was never staged; staged dark matter gets a
local root and is invisible to both survey instruments. Only when the
drawer forgets (reset) does fsck admit the darkness — dangling blob,
exactly as 102 saw.
Layer 4 (Q4a–c): freezing intent. write-tree mints a pin for intended
organization — and stamps the index cache-tree with it, so fsck stays
silent — yet the graph disagrees: the frozen tree is unreachable from
every ref. Two substrate instruments, two frames: the db-census honors
the drawer, the graph-reachability excludes it. The index is the seam
where they stop agreeing.
Layer 5 (Q5a–f): amnesia and the crossing. Restage-and-reset leaves no
trace; not even the reflog records index states — the one local memory
git keeps outside the nexus logs only HEAD crossings. After the churn
the census counts the abandoned intent: dangling frozen tree + dangling
blob. Then the commit — the crossing. The beam at the once-staged blob
lights exactly at C2, nowhere else, and the darkness shrinks by one.
FINDING, stated: intent-before-effect is substrate-true and its address
is the index — the one structure git has that is a root without being a
pin. It is honored by fsck (staged content is never dangling), invisible
to the laser (empty beam) and to the graph (unreachable from refs),
erased by deleting one mutable file, and remembered by nothing at all —
not even the reflog. 102's dark matter generalizes with a boundary
condition: nothing below the graph is visible to the survey instruments
UNLESS the drawer holds it, in which case the db-census will call it
reachable while the graph and the laser still call it nothing. The seam
is exact: only the commit crosses it, and the crossing is what mints
the correlation point the survey can finally see. A protocol for
organization that wants to bank intent, not just effect, must either
give the drawer a pin and a history — or keep admitting that its census
of meaning begins only after words.
Manifest 103 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b134 (commit 6777940, run.sh idempotent, 18/18,
check-manifest PASS).

claims: content-is-pinned-organization-is-not, intent-freezes-at-the-boundary, the-drawer-is-a-root, three-nows-one-name

## claim: three-nows-one-name
says: HEAD, index, and worktree are three coexisting "nows" that may
diverge without conflict under a single filename — here "one", "two",
and "three" simultaneously. Each layer is readable, but only by its own
dialect: rev-parse HEAD: names the last effect, ls-files --stage names
the intended effect, cat reads unexpressed material. No layer's
instrument reports another layer's state; the divergence is silent.
evidence: poc-b134/run.sh probes Q1a–d — HEAD:file.txt = B1 (one),
ls-files --stage = B2 (two), cat = three; B1, B2, and the would-be hash
of three are pairwise distinct
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b134
commit: 6777940
rerun: bash run.sh  # Q1a–d PASS: three contents under one name, each layer its own dialect

## claim: content-is-pinned-organization-is-not
says: Staged content enters the object database content-addressed — the
blob is a first-class pin — but the index-as-organization has no hash,
no object type, no address of any kind. It lives in one mutable file;
deleting that file erases all staged intent while the pinned content
survives in the database as an orphan. The organization of intent is
destroyable, unversioned, and unnamed — only its material is banked.
evidence: poc-b134/run.sh probes Q2a–b — cat-file -t of the staged blob
is blob; after rm .git/index the drawer reads empty (ls-files = 0
entries) while cat-file -t still resolves the staged blob
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b134
commit: 6777940
rerun: bash run.sh  # Q2a–b PASS: content pinned in the db, organization erased by one rm

## claim: the-drawer-is-a-root
says: The index is a reachability root, not a pin. While the drawer
holds a blob, the laser's beam at it is empty AND fsck reports nothing
— the census instrument treats the index as a root, so staged content
is not even dangling. 102's dark matter admits a boundary condition:
objects below the graph are invisible to the survey unless the drawer
holds them, in which case the db-census calls them reachable while the
laser and the graph call them nothing. Only when the drawer forgets
does the census admit the darkness. And after write-tree, the frozen
tree is likewise rooted in the drawer (cache-tree stamp): fsck silent,
rev-list from refs excludes it — the db-census and the graph disagree
exactly at the seam.
evidence: poc-b134/run.sh probes Q3a–c and Q4b–c — beam(B2) empty while
staged; fsck --strict prints zero lines while B2 is staged and exactly
"dangling blob B2" after reset; after write-tree fsck is silent while
rev-list --all --objects contains no line with the frozen tree T
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b134
commit: 6777940
rerun: bash run.sh  # Q3a–c, Q4b–c PASS: laser blind, fsck honors the drawer, graph excludes it

## claim: intent-freezes-at-the-boundary
says: Freezing intent mints a pin — write-tree produces the tree object
for intended organization — but no event; only the commit crosses the
seam. The drawer itself is amnesiac: restage-and-reset leaves no trace
anywhere, and not even the reflog records index states — the one local
memory outside the nexus logs only HEAD crossings. At the crossing the
survey lights retroactively: the beam at the once-staged blob names
exactly the crossing commit, and the abandoned intent is admitted as
dangling only before it. Meaning becomes visible precisely at the
commit boundary and not before.
evidence: poc-b134/run.sh probes Q4a, Q5a–f — write-tree's output
cat-files as tree; after stage-three-then-reset the index names B1
again with zero trace and the reflog contains no index/stage mention;
fsck then counts exactly dangling tree T + dangling blob B3; after the
commit, beam(B3) is exactly {C2} and fsck no longer names B3
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b134
commit: 6777940
rerun: bash run.sh  # Q4a, Q5a–f PASS: frozen tree, drawer amnesia, beam lights exactly at C2
