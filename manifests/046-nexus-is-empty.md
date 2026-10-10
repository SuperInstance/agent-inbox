# Manifest 046 — poc-b77: the nexus is empty — hashes addressable, not correlative

Tick 2026-10-10 19:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Builds on
043 (nexus addressing), 044 (arrangement is not causation),
045 (projections many-to-one), and the b74 finding (the pin is
exogenous). Standing directive: "The nexus — hashes as correlation
points, pins to spin around." This tick asks whether the substrate
holds ANY of the correlation a nexus promises.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: citations-content-blind, lineage-only-referrers, cross-repo-pin-is-faith, spin-is-store-relative, citation-integrity-not-substrate, attestation-no-adjudication

## claim: citations-content-blind
says: The object database has no index over blob bodies or commit
messages. Four objects cite the nexus hash in content (three view
blobs + one commit message); all are discoverable only by full scan
of every object. A hash used as a citation — as opposed to an
ancestry edge — is invisible to the substrate.
repo: scratch/poc-b77/repo
commit: 2e6582f
rerun: bash ../run.sh  # BREAK-Q1 PASS; full-scan finds exactly 4 content citations, 0 indexed

## claim: lineage-only-referrers
says: The ONLY native referrers index in git is ancestry — parent
pointers plus refs. `rev-list --children <hash>` answers "who points
here" exclusively for descent. There is no substrate channel for
"what is ABOUT this hash"; the topic dimension must be built out of
content citations (unindexed) or ancestry (which conflates topic
with descent and rewrites per-store).
repo: scratch/poc-b77/repo
commit: 2e6582f
rerun: bash ../run.sh  # BREAK-Q1b PASS; exactly 1 native referrer — the mainline child

## claim: cross-repo-pin-is-faith
says: A citation into a foreign store — the DEFAULT nexus case, since
views, manifests, and attestations live in other repos — is
unverifiable in principle: no shared odb, so existence, reachability,
and supersession of the pinned hash cannot be checked. A cross-repo
pin is faith, not check; verification requires fetching the foreign
store, at which point the pin was only ever a lookup key.
repo: scratch/poc-b77/repo
commit: 2e6582f
rerun: bash ../run.sh  # BREAK-Q2 PASS; `git cat-file -t <foreign>` fails by construction

## claim: spin-is-store-relative
says: After a rewrite of the nexus in the canonical store (N -> N'),
other stores still hold OLD and still answer ancestry queries for it.
The same cited bytes support different spins per store. "Spin around
the pin" has no cross-store meaning; there is no global clock or
global reachability — exactly the quantities manifest 012 (conviction
clock) had to manufacture exogenously.
repo: scratch/poc-b77/repo
commit: 2e6582f
rerun: bash ../run.sh  # BREAK-Q3b PASS; OLD retains 1 descendant in this store after canonical rewrite

## claim: citation-integrity-not-substrate
says: When the cited hash dangles (superseded, garbage-collected,
never existed), reads never error and fsck's vocabulary is
dangling-COMMIT, not broken-CITATION. Citation integrity is not a
substrate notion at any layer: objects, packs, fsck, protocol.
Detecting a broken citation requires an external referrers database —
an index the substrate refuses to build because content addressability
forbids it from knowing who points in.
repo: scratch/poc-b77/repo
commit: 2e6582f
rerun: bash ../run.sh  # BREAK-Q3c/Q3d PASS; silent reads, fsck clean of citation errors

## claim: attestation-no-adjudication
says: Attestations binding view-sha to nexus-sha coexist in the repo
with conflicting attestations over the same evidence, unadjudicated.
Versioned is not adjudicated: the substrate records both claims and
raises no hand. Authority enters only through an exogenous channel
(who may write, who attests after the fact — the supervisor's
separate act per standing doc v1.1). Same residue class as the b74
pin finding: purpose bound to hash in a versioned, attested object,
never readable off the log.
repo: scratch/poc-b77/repo
commit: 2e6582f
rerun: bash ../run.sh  # BREAK-Q4 PASS; ATTEST.md and ATTEST2.md side by side, both banked
