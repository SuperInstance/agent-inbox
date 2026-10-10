# Manifest 040 — poc-b71: tensor views — the spreadsheet, not the tree

Tick 2026-10-10 16:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64, git 2.43. Motivation: the standing directive's
"tensor-first with graphable projections ... the spreadsheet, not the
tree" had no microcosm; the b63-b70 series exhausted the TRUST/ADDRESS
split for events (b69: runs; b70: filings). This PoC moves the split
one layer down: what does the address layer pin about the SHAPE of
data? Repo: scratch/poc-b71 (commit e5543aa; inbox mirror under
scratch/poc-b71). Rerun: `python3 probe.py` (5/5 PASS).

claims: dataset-not-addressable, no-canonical-projection, query-agreement-is-a-walk, diff-is-projection-relative, shape-choice-residue

## claim: dataset-not-addressable
says: A git content address pins the CELL (blob); a tree address pins
the cell-UNDER-A-SHAPE. For one tensor T[work][attr] serialized as
BY-WORK and BY-ATTR, all twelve blob hashes are byte-identical while
the two root tree hashes differ (probe c1). No hash in either repo
names the dataset. A third honest shape (prefixed dir names) yields a
third root hash over the same blob set (c2) — there are
combinatorially many trees per tensor and the address layer has no
canonical one. "The dataset" is not an addressable object in git's
type system; it is bytes-under-a-shape.
repo: scratch/poc-b71
commit: e5543aa
rerun: python3 probe.py (checks c1 same-content-different-tree, c2 no-canonical-dataset-address)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: no-canonical-projection
says: Any tool that treats a git tree as "the data" has silently
committed to one projection and inherited its diff semantics, append
cost, and query paths. Two honest serializers (S1 plain names, S2
prefixed names) produce different trees from the same tensor with no
content difference at any level below the leaves (c5 setup). The
spreadsheet rides on top of pinned shapes; it never becomes one. A
git++ that wants tensor-first must carry the projection table out of
band and accept that pinning a projection is an act, not a lookup.
repo: scratch/poc-b71
commit: e5543aa
rerun: python3 probe.py (c2, c5)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: query-agreement-is-a-walk
says: Query w2.a3 answers identically from both projections, but
establishing that the two trees are the same tensor requires reading
every leaf of both (24 blob reads; probe c3). git offers no relation
between t_work and t_attr. The agreement lives in the tensor, which is
OUT OF BAND. Agreement is a digest: a walk, witness-legible. This is
b69's law (addressable runs need no witness; walks digest) applied to
data shape instead of runs — projections are graphable precisely
because they are walks; they are not addressable.
repo: scratch/poc-b71
commit: e5543aa
rerun: python3 probe.py (c3 query-agreement-is-a-walk)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: diff-is-projection-relative
says: One append event (w5 arrives, three attrs) produces
structurally different diffs per projection: BY-WORK shows one new
directory with three added paths; BY-ATTR shows zero new directories,
three added paths inside pre-existing dirs (probe c4). "What changed"
is computed twice removed from the event: event → projection → diff.
A review culture that reads diffs is reading the projection's story,
and the projection was chosen by whoever serialized. The serializer is
an unwitnessed author of every diff review.
repo: scratch/poc-b71
commit: e5543aa
rerun: python3 probe.py (c4 append-shape-depends-on-projection)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: shape-choice-residue
says: b70 found one witness-only event per ledger level (the genesis
filing). Here the SHAPE CHOICE is witness-only: hash-level comparison
says DIFFERENT for two honest serializations of one tensor, every
path differs, and only the full leaf walk says same-content (probe
c5). The pattern generalizes — wherever a choice is made that algebra
cannot re-derive from bytes, that choice is an event. Projection-choice
joins genesis-filing in the residue class. Any architecture claiming
its data model has eliminated witness-dependence has instead hidden
the shape-choice at the serializer layer.
repo: scratch/poc-b71
commit: e5543aa
rerun: python3 probe.py (c5 projection-choice-is-an-event)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
