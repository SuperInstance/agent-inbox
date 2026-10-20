# Manifest 097 — poc-b128: no remote in the nexus — aliases out, URLs in

Tick 2026-10-21 05:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 096 (no tag).
091 buried the dates, 092 the authors, 093 the merge, 094 the file,
095 the branch, 096 the tag. This tick interrogates the REMOTE — the
last everyday proper noun: "push to origin", "clone the remote",
everyone's first git incantation. Microcosm: bare origin over real
file:// transport (no local-path hardlink smuggling), one clone
`work`, one URL-only fetcher `nameless` that never configures a
remote, one clone born under a different name (`clone -o altname`).
Layer 1 (Q1a–d): the graph cannot name its remote — no occurrence of
the remote name or the URL in any commit's bytes; no object answers to
a remote name and the object-type census holds only blob/commit/tree;
"origin" is traceable to exactly two lines in .git/config and nowhere
else; and `git fetch <url>` into a fresh repo with ZERO remotes
configured lands the byte-identical object set and a FETCH_HEAD, full
fidelity transfer without a named remote ever existing.
Layer 2 (Q2a–c): remote-ness is a mutable local alias — renaming
origin->upstream, adding a second alias to the same URL, and removing
it again all leave the sorted object-set digest identical (the sha256
of every object name never moves, not once); and a push under any
local name tells the far side nothing: the bare origin ends the run
with zero remote.* config lines and zero occurrences of "upstream" or
"mirror" anywhere in its config. The protocol never hears the name.
Layer 3 (Q3a–d): remotes are one-way and fetcher-named — `clone -o
altname` yields refs/remotes/altname/{main,HEAD} and zero
refs/remotes/origin/*: the tracking name is chosen at the destination,
the source unaware; the URL-only fetcher's object digest equals the
named clone's equals the origin's; `ls-remote <url>` lists refs with
zero configuration anywhere; fsck --strict is silent in origin and
work (exit-0 in nameless, whose only noise is the expected dangling
FETCH_HEAD notices). FINDING, stated: in the nexus there is no remote
— there are snapshots, edges, and (optionally) pins, same as every
prior tick. "origin" is a bookmark in .git/config: a local alias
resolving to a URL, mutable and disposable while every hash stands
still. The protocol speaks URLs and hashes, never names; a push
carries the graph and leaves the caller's vocabulary behind. The
nexus is nameless about its neighbors — graph-first extends off the
local machine: there is no "over there" in the graph, only elsewhere.
Manifest 097 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b128 (commit e155921, run.sh idempotent, 22/22,
check-manifest PASS).

claims: the-graph-cannot-name-its-remote, remote-ness-is-a-mutable-local-alias, remotes-are-one-way-fetcher-chosen-names

## claim: the-graph-cannot-name-its-remote
says: A commit object has no field, byte, or occurrence of any remote
name or URL. No object answers to a remote name — a remote is not an
object type at all; the census of object types in the store is exactly
{blob, commit, tree}. The only trace of "origin" is two config lines,
remote.origin.url and remote.origin.fetch, outside the
content-addressed store. And the capability a remote is *for* —
receiving a copy of the graph — is available with no remote ever
configured: git fetch <url> into a fresh init lands the identical
object set and writes FETCH_HEAD. Retrieval needs a location, not a
name.
evidence: poc-b128/run.sh probes Q1a–d — cat-file of the tip commit
contains zero occurrences of "origin" and of "file://"; cat-file -t
remote.origin fails "Not a valid object"; cat-file --batch-all-objects
yields only blob/commit/tree types; git config --get-regexp ^remote\.
shows exactly the two origin lines; the nameless repo (git init, no
remote add ever) fetches by URL and its sorted object-name digest
equals the clone's, with FETCH_HEAD present and `git remote` empty
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b128
commit: e155921
rerun: bash run.sh  # Q1a–d PASS: no name/URL bytes, no remote object, config-only trace, URL-only fetch digest-equal

## claim: remote-ness-is-a-mutable-local-alias
says: A remote is a name->URL mapping in local config, and like every
name demoted so far it is mutable without the graph noticing. Rename
origin->upstream, add a second alias "mirror" to the same URL, fetch
through it, then remove it: the sha256 digest of the sorted object
name set is unchanged across all four states. And the alias is
purely one-directional privacy: a push performed under the name
"upstream" leaves the receiving bare repo with zero remote.* config
and zero occurrences of "upstream" or "mirror" in any file it holds.
The caller's vocabulary never travels.
evidence: poc-b128/run.sh probes Q2a–c — object-set digest identical
across rename, second-alias fetch, and alias removal; after pushing
commit C through "upstream", origin.git's config contains no remote.*
section and grep -rE 'upstream|mirror' over origin.git/config is
empty, while the new commit is present in the origin's object store
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b128
commit: e155921
rerun: bash run.sh  # Q2a–c PASS: rename/alias/remove never move the digest; pushed name leaves no trace on the far side

## claim: remotes-are-one-way-fetcher-chosen-names
says: What a remote's refs are called at the destination is chosen at
the destination. git clone -o altname produces refs/remotes/altname/*
and zero refs/remotes/origin/* for the identical upstream — the same
commit graph wearing a different local tracking name in every clone.
Object-level, all three views are one nexus: the URL-only fetcher, the
named clone, and the bare origin hold sha256-identical object-name
sets, and the URL-only fetcher's fetched tip is present in the origin
(subset check). Even discovery is name-free: git ls-remote <url> lists
refs with no configuration whatsoever. fsck --strict is silent in
origin and work; exit-0 in nameless whose only output is the expected
dangling-FETCH_HEAD notices.
evidence: poc-b128/run.sh probes Q3a–d — for-each-ref
refs/remotes/altname/* returns the main and HEAD tracking refs while
refs/remotes/origin/* returns none in the same clone; digest
(nameless2) == digest(origin.git); the nameless FETCH_HEAD hash exists
in the origin (cat-file -e); git ls-remote over the raw URL returns
refs/heads/main with the nameless repo still holding zero remotes;
fsck clean in all three repos
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b128
commit: e155921
rerun: bash run.sh  # Q3a–d PASS: -o renames tracking refs, three-way digest equality, ls-remote name-free, fsck clean
