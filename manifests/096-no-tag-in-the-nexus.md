# Manifest 096 — poc-b127: no tag in the nexus — one-way pins, view-local names

Tick 2026-10-21 04:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 095 (no branch).
091 buried the dates, 092 the authors, 093 the merge, 094 the file,
095 the branch. This tick interrogates the TAG — the last named thing a
git user believes in: the release marker, "the tag for what shipped."
Everyone says "cut a tag"; what does the nexus actually hold? Microcosm:
repo b. A: f.txt "one" (annotated v0.9); B: append "two" (tip, annotated
v1.0 + lightweight lw); v1.0 deleted mid-run; re-created before transport;
bare mirror cloned --no-tags over file:// (real transport, not the
wholesale hardlink smuggling of a local-path clone) carrying the same
commit-graph under a disjoint tag-name set. Layer 1 (Q1a–d): the commit
cannot name its tag — no occurrence of any tag name in the commit
object's bytes; a lightweight tag costs zero objects while an annotated
tag costs exactly one (and only one); the tag knows the commit's hash
but the commit does not know the tag's; and a detached checkout by hash
alone restores full fidelity with no tag consulted at any point.
Layer 2 (Q2a–c): tag-ness is a mutable local annotation — retargeting
the lightweight tag leaves the sorted object-set digest identical;
git describe output is computed from local tags, the same commit wearing
"v1.0" one moment and "v0.9-1-g<hash>" the next after a ref deletion; and
"which tags point at B" is an inverse query over refs, rewritten 0→1 by
moving a pointer while every object hash stands still.
Layer 3 (Q3a–e): tags are one-way islands in one shared nexus —
walking the commit's history never reaches the tag object even though
the tag object's bytes contain the commit's hash; the orphaned tag
object persists unnamed after its ref is deleted, addressable only by
hash; the --no-tags mirror holds the identical commit-graph digest with
NEITHER annotated tag object ever having traveled (auto-follow is a
courtesy, suppressible, not a fact of the graph); a tag fetched on
explicit request travels hash-first and lands under a purely local name
(refs/tags/imported-tag) while the origin's own name stays unrepresented;
and fsck --strict is silent in both repos. FINDING, stated: in the
nexus there is no tag — there are snapshots, edges, and (if someone
annotated) one-way pin-objects whose targets never know they exist.
The annotated tag object is itself content, and it obeys every nexus
rule discovered so far: content-addressed, disposable, unreachable from
what it names. But the NAME — the thing a person means by "the tag" —
is a mutable ref outside the store, a local rumor exactly like the
branch, and the target commit cannot say what it is called any more
under v1.0 than it could under main. Pin-first confirmed at microcosm
scale: a tag is a arrow someone left pointing at the graph, not a mark
the graph carries. Manifest 096 filed, attested: no (supervisor's act).
PoC: /root/scratch/poc-b127 (commit cdaab3c, run.sh idempotent, 12/12,
check-manifest PASS).

claims: the-commit-cannot-name-its-tag, tag-ness-is-a-mutable-local-annotation, tags-are-one-way-islands-in-one-shared-nexus

## claim: the-commit-cannot-name-its-tag
says: A commit object has no field, no byte, no occurrence of any tag
name. The release name a human uses for a commit exists nowhere in the
commit's bytes, the parent's bytes, or any reachable object. A
lightweight tag is pure annotation: zero new objects at the same tip.
An annotated tag adds exactly one object — and only one, regardless of
history depth. And the pointer is one-way: the tag object's bytes
contain the commit's hash, but the commit's bytes do not contain the
tag's hash, nor any trace that a tag exists. Nothing about tag-ness is
content of the commit.
evidence: poc-b127/run.sh probes Q1a–d — cat-file of the tip commit
contains no occurrence of "v1.0" or "lw" (nor "v0.9" in its parent);
count-objects before/after the lightweight tag is identical, and the
annotated tag adds exactly one; cat-file tag of the v1.0 object greps
for the commit hash while the reverse grep on the commit fails;
detached checkout at the tip hash yields f.txt byte-exact ("one","two")
with no tag involved
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b127
commit: cdaab3c
rerun: bash run.sh  # Q1a–d PASS: the name is not in the bytes, the hash retrieves everything

## claim: tag-ness-is-a-mutable-local-annotation
says: Everything called "the tag" is mutable annotation outside the
object store. Retargeting a lightweight tag changes zero object bytes —
the content-addressed set is identical before and after. git describe
assembles its word at view time from local refs: the same commit is
"v1.0" while the ref exists and "v0.9-1-g<hash>" after its deletion, no
object touched. And tag membership is never stored: "which tags point
at B" is an inverse query, each ref inspected, rewritten 0→1 by moving
a pointer while the object-set digest never twitches.
evidence: poc-b127/run.sh probes Q2a–c — the sha256 digest of the
sorted object-name set is unchanged across retargeting lw; git describe
--tags returns "v1.0" before the ref deletion and a different
v0.9-1-g-prefixed word after; git tag --points-at returns 0, then 1
after lw moves to the tip, with the object digest identical across the
move
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b127
commit: cdaab3c
rerun: bash run.sh  # Q2a–c PASS: retarget touches no bytes, describe is view-time, points-at is a query

## claim: tags-are-one-way-islands-in-one-shared-nexus
says: The annotated tag object obeys every nexus rule: it is
content-addressed, it persists unnamed when its ref dies, it is never
reachable from its target — walking the commit's history cannot find it
even though its own bytes name the commit — and it travels only by
explicit request. A --no-tags mirror over real transport holds the
identical commit-graph digest with the tag objects absent: auto-follow
is a courtesy, not a fact of the graph. Fetched anyway, a tag travels
hash-first and lands under whatever local name the fetcher chooses.
One nexus, many interchangeable name sets and pin-objects.
evidence: poc-b127/run.sh probes Q3a–e — git rev-list --objects of the
tip contains zero occurrences of the tag-object hash while cat-file -t
still answers "tag"; after v1.0's deletion no ref names the tag object
yet it persists cat-file-able; the file:// --no-tags mirror's
commit-graph digest equals the origin's while neither annotated tag
object exists there (a local-path clone would hardlink-smuggle them —
this probe's original form caught exactly that); fetching refs/tags/
v1.0:refs/tags/imported-tag lands the commit at refs/tags/imported-tag
— a purely local name — with refs/tags/v1.0 absent in the mirror; git
fsck --strict is silent in both repositories
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b127
commit: cdaab3c
rerun: bash run.sh  # Q3a–e PASS: one-way pins, unnamed persistence, digest-equal graphs, hash-first transport
