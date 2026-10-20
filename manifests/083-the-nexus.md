# Manifest 083 — poc-b114: the nexus — correlation by content hash across disjoint histories

Tick 2026-10-20 22:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing theses "hashes as correlation points, pins to spin around" and
"the nexus": three writers (x, y, z) build three standalone repos — no
shared origin, no fetch between them, zero common ancestry. x writes
spec.txt; y writes imported/spec.md with BYTE-IDENTICAL content plus a
local/variant.txt that is the same doc plus one trailing newline; z
archives a byte-identical copy later, telling no one. A reader fetches
all three into one object store and joins by hash. Four probes, run.sh
idempotent (double run byte-identical). Layer 1 (Q1): `git merge-base
x y` empty — the histories are disjoint; nothing the writers did links
them. Layer 2 (Q2): the shared blob occurs exactly once in the reader's
object store — dedup means the substrate silently merged all three
copies before any reader looked. Layer 3 (Q3): the nexus join — the
hash d3d239f5... is a pin with three carriers (x:spec.txt,
y:imported/spec.md, z:archive/spec-copy.txt); z auto-joined with no
action from x or y; correlation is a reader-side act over a write-only
substrate. Layer 4 (Q4): THE FINDING — y's variant.txt, semantically the
same spec plus one trailing newline, hashes to 554a40c8... and is NOT a
pin; the nexus sees bytes, not meaning; near-duplicates are invisible
to the substrate. FINDING, stated: a content hash is a correlation
point, not a fact about identity. It joins exactly-identical bytes
across otherwise disjoint histories with zero writer coordination —
but semantic sameness (same doc modulo encoding) cannot be resolved
at the substrate; it must be re-materialized by a reader-side
renderer. The substrate holds exact identity only; meaning is, again,
one layer up. Same relocation as 082 (conflict is a rendering
artifact), 081 (arithmetic is renderer-side), 080 (pairing reader-side),
079 (rightness reader-side): every layer of structure or judgment git
appears to enforce natively is structure or judgment a renderer chose
to materialize.

Manifest 083 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b114 (commit b2aa34d, run.sh idempotent, 4/4,
check-manifest PASS).

claims: disjoint-histories-zero-ancestry, substrate-silently-dedups, hash-join-is-reader-side, exact-bytes-only-near-duplicate-invisible

## claim: disjoint-histories-zero-ancestry
says: The three writer repos share no commits, no merge base, no
remote. Verified mechanical: `git merge-base x y` against the reader's
fetched refs exits non-empty-empty — no common commit exists to
recover. Whatever correlation will exist between these histories was
created by none of their writers.
evidence: poc-b114/run.sh probe Q1, build/reader ref merge-base check
repo: /root/scratch/poc-b114
commit: b2aa34d
rerun: bash run.sh  # Q1 PASS: merge-base empty, zero common commits

## claim: substrate-silently-dedups
says: Three repos each carrying the same logical document store one
physical object, not three. The reader's object store deduplicates by
construction: the second and third copies cost nothing and overwrite
nothing. Merging, at the object layer, already happened silently
before any reader projected a view.
evidence: poc-b114/run.sh probe Q2, cat-file --batch-all-objects count of the spec hash == 1
repo: /root/scratch/poc-b114
commit: b2aa34d
rerun: bash run.sh  # Q2 PASS: three repos, one physical object

## claim: hash-join-is-reader-side
says: The nexus pin d3d239f5... carries (x:spec.txt), (y:imported/spec.md),
(z:archive/spec-copy.txt). z joined the correlation with no action from
x or y — nobody announced, nobody subscribed. The substrate is
write-only; correlation is a read-side act performed over fetched
objects. A pin is a point any number of histories can independently
land on and around which a reader can spin projections.
evidence: poc-b114/run.sh probe Q3, carriers.txt intersection listing exactly one pin with three carriers
repo: /root/scratch/poc-b114
commit: b2aa34d
rerun: bash run.sh  # Q3 PASS: one pin, 3 carriers, no writer coordination

## claim: exact-bytes-only-near-duplicate-invisible
says: y's variant.txt — the identical document plus one trailing
newline — hashes to 554a40c8... and does not appear in the pin set.
The nexus resolves exact identity only. Semantic sameness across
encoding, whitespace, or format differences is not substrate-resolvable;
a reader that wants "same doc modulo rendering" must build that
normalization itself, one layer up. The substrate is blind to
meaning by design, and every meaning claim is a renderer's claim.
evidence: poc-b114/run.sh probe Q4, variant hash absent from pins.txt
repo: /root/scratch/poc-b114
commit: b2aa34d
rerun: bash run.sh  # Q4 PASS: same doc + one byte -> NOT a pin; nexus sees bytes, not meaning
