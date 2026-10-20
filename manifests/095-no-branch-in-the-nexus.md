# Manifest 095 — poc-b126: no branch in the nexus — graph yes, branch no

Tick 2026-10-21 04:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 094 (no file).
090 buried the pointer's biography, 091 the dates, 092 the authors,
093 the merge, 094 the file. This tick interrogates the BRANCH — the
unit the standing directive says to demote: "graph-first, not
branch-first." Everyone speaks in branches; what does the nexus
actually hold? Microcosm: repo b. A: f.txt "one"; B: append "two" (tip,
three branches pointing at it by Q1's end); rename of the mainline to
trunk mid-run; wip commit C orphaned by branch deletion; bare mirror
carrying the same object set under a disjoint name set; D committed
after the mirror exists, fetched under a purely local name. Layer 1
(Q1a–c): the commit cannot name its branch — no occurrence of the
branch name anywhere in the commit object's bytes; two more branches
at the same tip add exactly zero objects; and a detached checkout by
hash alone restores full fidelity, no name needed at any point.
Layer 2 (Q2a–c): callability is a mutable local annotation —
renaming the mainline main→trunk leaves the entire object set
byte-identical (hash of every object unchanged); decoration exists
only at view time, assembled from refs by the flag, absent from the
unflagged log of the same commit; and "which branches contain B" is
not a stored fact but an inverse reachability query — moving hotfix
to A changes the answer 3→2 while the object-set digest never
twitches. Layer 3 (Q3a–d): one nexus, any annotation — orphaned
content persists unnamed (C survives branch deletion, addressable
only by hash, no ref names it); the mirror carries the identical
object set under a disjoint name set (trunk there, zed here, same
digest, same tip hash); transport is hash-first (D travels from
origin to mirror fetched as trunk but lands under refs/heads/
imported — a name that exists nowhere else, chosen by the fetcher,
while refs/heads/trunk remains absent in the mirror); and fsck
--strict is silent in both repos. FINDING, stated: in the nexus
there is no branch — there are snapshots and edges. A commit cannot
say what it is called; callability is a mutable annotation kept
outside the content-addressed store, computable only as an inverse
query over local pointers, disposable and re-nameable at will while
the nexus never notices. The branch — the thing a person means when
they say "my branch", "merge to main" — lives in the refs, not the
substrate. Graph-first, confirmed at microcosm scale: the graph is
the fact, the branch is a local rumor about it. Manifest 095 filed,
attested: no (supervisor's act). PoC: /root/scratch/poc-b126 (commit
450bb0e, run.sh idempotent, 10/10, check-manifest PASS).

claims: the-commit-cannot-name-its-branch, callability-is-a-mutable-local-annotation, one-nexus-any-annotation

## claim: the-commit-cannot-name-its-branch
says: A commit object has no field, no byte, no occurrence of any
branch name. The name a human uses for a commit exists nowhere in the
commit's bytes, in the tree's bytes, or in any object the commit
reaches. Names live exclusively in refs — files outside the
content-addressed store. Additional branches at the same tip are
free: zero new objects. And the hash alone suffices to restore the
full state with complete fidelity — the name contributes nothing to
retrieval. Nothing about callability is content.
evidence: poc-b126/run.sh probes Q1a–c — cat-file of the tip commit
contains no occurrence of "main"; count-objects before and after
creating feature-x and hotfix at the tip is identical; detached
checkout at the tip hash yields f.txt byte-exact ("one","two") with
no branch involved
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b126
commit: 450bb0e
rerun: bash run.sh  # Q1a–c PASS: the name is not in the bytes, the hash retrieves everything

## claim: callability-is-a-mutable-local-annotation
says: Everything called "the branch" is a mutable pointer outside the
object store. Renaming the mainline changes zero object bytes — the
content-addressed set is identical before and after, because the
store was never touched. Decoration — "(HEAD -> trunk, feature-x)" —
is assembled at view time from the refs directory; the same commit
wears the annotation or not depending on a display flag. And branch
"membership" is never stored: it is an inverse query, each ref walked
to see what it can reach. Move a branch and the answer set changes
while every object hash stands still. Callability is rewritable,
view-local, and computed — never a fact of the graph.
evidence: poc-b126/run.sh probes Q2a–c — the sha256 digest of the
sorted object-name set is unchanged across main→trunk; git log
--decorate -1 shows "HEAD -> trunk" where plain git log -1 shows no
parenthesis at all; git branch --contains returns 3, then 2 after
hotfix moves to A, with the object digest identical across the move
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b126
commit: 450bb0e
rerun: bash run.sh  # Q2a–c PASS: rename touches no bytes, decoration is view-time, membership is a query

## claim: one-nexus-any-annotation
says: The object store can be shared byte-for-byte across name sets
that share nothing. A bare mirror holds the identical object digest
under a disjoint set of branch names — same nexus, different rumors.
Orphaned content persists with no name at all, addressable only by
hash until the last local pointer expires. And transport is
hash-first: a commit fetched from a remote travels by content hash
and lands under whatever local name the fetcher chooses — a name that
exists nowhere else, while the remote's own name remains unrepresented
locally. The nexus is common; the callings are local, plural, and
interchangeable.
evidence: poc-b126/run.sh probes Q3a–d — commit C answers cat-file -t
with "commit" after its branch is deleted and no ref names it; the
mirror's sorted object digest equals the origin's while origin names
the tip "trunk" and the mirror names it "zed"; fetching after a new
commit D lands it at refs/heads/imported in the mirror — a purely
local name — with refs/heads/trunk absent there; git fsck --strict is
silent in both repositories
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b126
commit: 450bb0e
rerun: bash run.sh  # Q3a–d PASS: content unnamed persists, one object set many name sets, transport by hash
