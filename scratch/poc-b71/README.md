# poc-b71 — tensor views: the spreadsheet, not the tree

Microcosm for the standing directive's "tensor-first with graphable
projections ... the spreadsheet, not the tree." The recent series
(b69 run-records, b70 dereference-floor) exhausted the TRUST/ADDRESS
split for *events*. This PoC asks the same split's question one layer
down: what does the address layer pin about *the shape of data*?

World: a dataset as a tiny tensor T[work][attr] (4 works × 3 attrs,
unique cell values). Two honest serializations into git trees:
BY-WORK (`by-work/<w>/<a>`) and BY-ATTR (`by-attr/<a>/<w>`). Same
tensor, same blobs, different trees. The probe asks what mathematics
can say about "the dataset" independent of its serialization.

## Stages (probe.py, 5/5 PASS)

- **c1 same-content-different-tree** — the twelve blob hashes are
  byte-identical across the two projections; the two root tree hashes
  differ. Git's content address pins the CELL; the tree address pins
  the cell-UNDER-A-SHAPE. No hash in either repo names the dataset.
- **c2 no-canonical-dataset-address** — a third honest shape
  (prefixed directory names, serializer S2's equally defensible
  choice) yields a third root hash over the same blob set. There are
  combinatorially many trees per tensor; the address layer has no
  canonical one. "The dataset" is not an addressable object in git.
- **c3 query-agreement-is-a-walk** — `w2.a3` answers identically from
  both projections, but establishing that the two trees are the same
  tensor requires reading every leaf of both (24 blob reads here).
  git offers no relation between `t_work` and `t_attr`. The agreement
  lives in the tensor, which is OUT OF BAND. Agreement is a digest:
  a walk, witness-legible — exactly b69's law (walks digest) applied
  to data shape instead of runs.
- **c4 append-shape-depends-on-projection** — one event (w5 arrives
  with three attrs). BY-WORK diff: one new directory, three added
  paths. BY-ATTR diff: zero new directories, three added paths in
  pre-existing dirs. Same event, different narratives: the diff's
  "what changed" is a property of the projection, not the event.
  Event COUNT per projection also differs at scale (one new subtree
  vs N insertions into N subtrees).
- **c5 projection-choice-is-an-event** — two honest serializers, same
  tensor: hash-level comparison says DIFFERENT, every path differs,
  and only the full leaf walk says same-content. There is no
  algebraic test distinguishing "two projections of one tensor" from
  "two different datasets" below the cost of walking everything.
  The serializer's choice — prefix, axis order, nesting — is an
  event. It is witness-legible, not address-legible.

## What broke (the finding)

1. **The dataset is not an addressable object.** Git addresses
   bytes-under-a-shape. "The spreadsheet" — the tensor — has no
   native hash. Every tool that treats a git tree as "the data" has
   silently committed to one projection and inherited its diff
   semantics, its append cost, and its query paths. This is not a
   git bug; it is git's type system. Any git++ that wants
   tensor-first must carry the projection table out of band and
   accept that pinning a projection is an act.
2. **The residue law occurs at the data-model layer.** b70 found
   one witness-only event per ledger level (the genesis filing).
   Here: the SHAPE CHOICE is witness-only. Two more occurrences in
   this PoC alone: the agreement walk (c3) and the serializer's
   naming (c5). The pattern generalizes — wherever a choice is made
   that algebra cannot re-derive from bytes, that choice is an
   event. Projection-choice joins genesis-filing in the residue
   class.
3. **Diffs are projection-relative narratives, not events.** One
   append produced structurally different diffs (c4). "What
   changed" is computed twice removed from the event: event →
   projection → diff. A review culture that reads diffs is reading
   the projection's story, and the projection was chosen by
   whoever serialized. The serializer is an unwitnessed author of
   every diff review. (In this PoC the serializer is me; that is
   the demo.)
4. **Corollary for git.pp's "graphable projections":** projections
   are graphable precisely because they are walks (enumerable,
   digestible); they are not addressable. A projection query
   ("show me by attr") is answered by walking the pinned shape —
   or by an index, and the index is itself a projection (recursion,
   same as b70 c3/c4's relocation). The spreadsheet rides on top of
   pinned shapes; it never becomes one.

## Rerun

```sh
python3 probe.py    # 5/5 PASS
```

Witness: session agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Env of record: python 3.12.3, x86_64, git 2.43.
