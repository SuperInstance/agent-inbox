# Manifest 098 — poc-b129: no HEAD in the nexus — the reader's bookmark, the door's key

Tick 2026-10-21 05:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, dissolving series, next link after 097 (no remote).
091 buried the dates, 092 the authors, 093 the merge, 094 the file,
095 the branch, 096 the tag, 097 the remote. This tick interrogates
HEAD — the last everyday proper noun of the porcelain vocabulary:
"checkout HEAD", "detached HEAD", the incantation's fixed star.
Microcosm: bare origin over real file:// transport, clone `work`, a
refspec-only fetcher, a clone trio (default / -b topic / --no-checkout),
and an isolated-location clone for the deletion probe so repo
discovery cannot escape upward into a parent repository (an early run
inside /root/scratch misread the parent store as this one — the
substrate's own confusion, logged as the probe's first lesson).
Layer 1 (Q1a–e): the graph cannot name its HEAD — zero occurrences of
"HEAD" in any object content; HEAD resolves as a symbolic ref, never
as an object name; it is one local text file (.git/HEAD, one line) and
appears nowhere under refs storage; and an explicit-refspec fetch into
a fresh repo lands the digest-identical graph while the receiving HEAD
stays unborn, never consulted.
Layer 2 (Q2a–c): HEAD is a mutable local bookmark — attached,
detached, on another branch, and unborn are four digest-identical
stores; hand-echoing a new branch name into .git/HEAD moves the
bookmark while the object store is indifferent; and a commit made
detached vs attached with identical content, message, author,
committer, and timestamps IS the same object — detachedness is not
representable in commit bytes, so the graph cannot say a commit was
born detached.
Layer 3 (Q3a–e): the protocol treats HEAD as one ref among others —
three clones (default, -b, --no-checkout) hold one object digest under
three different HEAD bytes and worktree presences; ls-remote
advertises HEAD as a symref courtesy; hand-moving the bookmark between
existing branches never moves a hash; and the deletion probe: remove
.git/HEAD and every command — porcelain or plumbing, discovery or
explicit --git-dir — reports "not a git repository", while the shell
sees a complete object store and intact refs on disk. The one name the
repository machinery itself demands. Restore the one-line file and
everything returns, digest unmoved. FINDING, stated: in the nexus
there is no HEAD. Every everyday proper noun — dates, authors, merges,
files, branches, tags, remotes, and now HEAD — is a local rumor the
graph never repeats; snapshots, edges, pins, nothing more. But HEAD
has a second job none of the others had: it is not only the reader's
bookmark, it is the key the substrate demands before it will open the
door at all. The graph doesn't carry it; the DIRECTORY insists on it.
Naming is load-bearing for access, never for content. The dissolving
series closes here: the nexus has no everyday proper nouns left.
Manifest 098 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b129 (commit ae631ad, run.sh idempotent, 33/33,
check-manifest PASS).

claims: the-graph-cannot-name-its-head, head-is-a-mutable-local-bookmark, head-is-the-key-the-door-demands

## claim: the-graph-cannot-name-its-head
says: No object in the store contains the byte sequence HEAD, so the
graph cannot name its own entry point. HEAD resolves only as a
symbolic ref — an indirection through the refs namespace — never as an
object name; there is no object type for it, and it appears nowhere
under refs storage, packed or loose. Its entire existence is one line
of local text, .git/HEAD, outside the content-addressed store. And the
capability a default branch is FOR — receiving a copy of the graph —
needs no HEAD at all: an explicit-refspec fetch lands the
digest-identical object set in a repo whose HEAD was never consulted
and remains unborn.
evidence: poc-b129/run.sh probes Q1a–e — cat-file --batch-all-objects
content grep for HEAD returns zero; rev-parse --symbolic-full-name
HEAD yields refs/heads/main (a ref path, not an object); .git/HEAD is
one line reading "ref: refs/heads/main"; grep -r HEAD over .git/refs
and packed-refs is empty; the refspec-only fetcher's sorted object-name
digest equals the origin's with its HEAD still pointing at an unborn
branch
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b129
commit: ae631ad
rerun: bash run.sh  # Q1a–e PASS: no HEAD bytes in objects, ref-only resolution, single-file trace, URL/refspec transfer needs no HEAD

## claim: head-is-a-mutable-local-bookmark
says: HEAD is a bookmark that moves without the graph noticing.
Attached, detached, re-pointed at another branch, or pointed at an
unborn name, the sha256 digest of the sorted object set never moves.
Hand-echoing a different branch name into .git/HEAD moves the
bookmark; the object store is indifferent. And detached-ness is not
even representable: a commit made on a detached HEAD and a commit
made on a branch, with identical content, message, author, committer,
and timestamps, ARE the same object — same hash — so no history can
ever say which way a commit was born. What the graph cannot
represent, the graph cannot carry.
evidence: poc-b129/run.sh probes Q2a–c — digest identical across four
HEAD states (main, detached, feature, unborn ghost); echo-rewrite of
.git/HEAD changes symbolic-ref output while digest holds; two
commit-tree-equivalent porcelain commits, one detached and one
attached, under fixed GIT_AUTHOR_DATE/GIT_COMMITTER_DATE, produce
byte-identical objects (same hash), and neither object's bytes mention
HEAD or detach
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b129
commit: ae631ad
rerun: bash run.sh  # Q2a–c PASS: four states one digest, bookmark rewritable by echo, detached==attached at equal bytes

## claim: head-is-the-key-the-door-demands
says: The protocol treats HEAD as one advertised ref among others —
ls-remote --symref offers it as a courtesy, clone -b and
--no-checkout show the graph arriving whole under different HEAD bytes
and worktree presences, all clones digest-identical. But locally,
HEAD is the one name the repository MACHINERY insists on: delete
.git/HEAD and git refuses to treat the directory as a repository for
every command — porcelain or plumbing, path discovery or explicit
--git-dir — while the shell can see a complete object store and
intact refs on disk. HEAD is load-bearing for access to the graph,
never for the graph's content; and the moment the one-line file is
restored, every command returns and no hash has moved.
evidence: poc-b129/run.sh probes Q3a–e — digests equal across the
clone trio; symbolic-ref HEAD differs (main vs topic) with identical
digests; ls-remote --symref prints "ref: refs/heads/main" for HEAD;
after mv .git/HEAD away, git status and git cat-file -t both answer
"not a git repository" even with explicit --git-dir, while find over
.git/objects returns the pre-deletion count and
.git/refs/heads/main still names the tip; after restore, status
exits 0 and the digest equals the origin's; fsck --strict silent in
origin and c1
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b129
commit: ae631ad
rerun: bash run.sh  # Q3a–e PASS: courtesy symref, one digest many HEADs, --git-dir locked out while store+refs intact on disk
