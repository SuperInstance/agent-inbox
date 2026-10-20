# Manifest 079 — poc-b110: snap-to-the-triangle. Rightness is not rowable

Tick 2026-10-20 20:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing list essay: snap-to-the-triangle.md. Its claims: git.pp is
language-fluid — devices agree at the content level, below language;
the spreadsheet is first-class, not the tree; each projection IS the
simplification (the difference is not mathematical, it is the
middle-management compilers); and the 3-4-5 snap — pattern recognition
over computation, see the right pinning and the trigonometry never
happens. Model: one tiny substrate (2 commits, 6 blobs, 4 refs:
v1.0->C1, v1.1->C2, alias->C2, main->C2). Five probes, 5/5, run.sh
idempotent (double run identical). The finding is a three-layer
decomposition of the snap. Layer 1 (Q1/Q2): the agreement claims are
exactly right — two projections implemented with zero shared code
(git plumbing vs a from-scratch zlib tree-walker) and two languages
(git hash-object vs bare hashlib sha1) land on identical hashes; the
substrate genuinely hosts agreement below language. Layer 2 (Q3/Q4):
tree-as-only-perspective is the cage, precisely as essayed — ref→blob
containment needs a brute-force walk of every ref's every tree (4/4
refs, no index exists), the tree renders a cross-sheet join key and a
structural leaf blob with identical shape (mode+type only), and the
equivalent of one sheet join costs two full recursive listings whose
intersection is never written. Layer 3 (Q5): the snap itself splits.
CONSTRAINT is checkable at the substrate: v1.1 and alias both parse as
commits, both are descendants of v1.0, both GOOD. RIGHTNESS is not
rowable: only v1.1 splines — a downstream sheet row cites tag:v1.1,
nothing cites alias — and no byte in the substrate separates them. The
3-4-5 is real, but which pinning is the snap is decidable only by the
reader holding the target. Rhymes with 046 (no index), 078 (the snap
lives in the reader): 078 located the beam; 079 shows even the
triangle-recognition step — the essay's core gesture — is reader-side,
because the substrate can check satisfaction but cannot store flavor.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: projections-agree-at-the-hash, agreement-below-language, tree-only-is-the-cage, the-projection-is-the-simplification, constraint-checkable-rightness-reader-side

## claim: projections-agree-at-the-hash
says: The essay's "not mathematically different" made mechanical. A
tree-path reader (git rev-parse v1.1:dir/b.txt) and a cell-address
reader (from-scratch python zlib tree-walker reading .git files
directly, zero shared code with the first) resolve the same (pin, cell)
pair to the same blob: 134ee5b. Two implementations that never exchanged
a protocol agree perfectly because the graph IS the agreement — the
projection is a view, the hash is the treaty. Whatever a spreadsheet
adds over a tree, it is not new bytes; it is a different motion over
the same fixed points.
repo: /root/scratch/poc-b110
commit: cdc433c
rerun: bash run.sh  # Q1 PASS — tree-path == cell-address: 134ee5b5137d85ff806dd05c43f7bbe8eeee3d2a

## claim: agreement-below-language
says: The essay's boldest line — "no shared language, no protocol
negotiation, just matching content" — verified at the smallest scale.
git hash-object on note.txt and a bare python hashlib.sha1 over the
framed bytes (b"blob 5\0NOTE\n") return 2a7999c... from both sides. No
library is shared, no format was negotiated: the framing rule is part of
the content format itself, so implementing the format IS joining the
agreement. Devices below language do not converge on a protocol; they
converge on bytes. This is the substrate property every higher git++
claim silently stands on.
repo: /root/scratch/poc-b110
commit: cdc433c
rerun: bash run.sh  # Q2 PASS — git hash-object == bare sha1: 2a7999c13f56a64636522713aa5f2eadb2ed7920

## claim: tree-only-is-the-cage
says: Trees give deducible logic across history but two questions the
essay's spreadsheet answers natively are brute-force or invisible from
the tree alone. (a) "Which live refs contain blob SHARED?" — no
ref→blob index exists; the only route is a full recursive walk of every
ref (here 4/4 refs hit, 4 walks; at scale, refs × trees). (b) The tree
renders the cross-sheet join key (shared.txt, cited downstream) and a
pure structural leaf (dir/b.txt) with identical shape — "100644 blob"
— and a grep for pin/join/ref over the recursive listing returns 0
rows. Which cell is load-bearing is not in the tree at any zoom. The
cage is not that trees are wrong; it is that the reference dimension is
absent from the only perspective trees offer.
repo: /root/scratch/poc-b110
commit: cdc433c
rerun: bash run.sh  # Q3a/Q3b BREAK — 4/4 refs via brute walks; join key and leaf indistinguishable in tree shape

## claim: the-projection-is-the-simplification
says: The middle-management claim, made concrete as cost asymmetry.
Resolving (v1.1, shared.txt) in the sheet projection takes one join
pass and returns the join as data: SHARED's hash appears at both
(v1.0, shared.txt) and (v1.1, shared.txt) — the pin-join is IN the
output. The tree-perspective equivalent — "where else does this
content appear?" — requires two full recursive listings (ls-tree -r
v1.0, ls-tree -r v1.1) plus a reader-side set intersection, and the
result is never written anywhere. Same bytes, same correctness; the
difference is that the sheet's recompute writes the correlation as a
row while the tree leaves it implicit in two listings a reader must
hold simultaneously. Projections do not change the substrate — they
change what the reader can carry out of it in one hand.
repo: /root/scratch/poc-b110
commit: cdc433c
rerun: bash run.sh  # Q4 PASS — sheet join 1 pass vs 2 full listings; only the sheet writes the join

## claim: constraint-checkable-rightness-reader-side
says: THE FINDING. The 3-4-5 snap decomposes into two predicates with
different owners. CONSTRAINT — candidate is a commit, candidate
descends from v1.0 — is substrate-checkable: both v1.1 and alias pass
(merge-base --is-ancestor GOOD), and there is no third candidate test
to run. RIGHTNESS — this is the pinning that splines — fails both
candidates identically at the substrate: v1.1 continues (a downstream
row cites tag:v1.1, continuations=1), alias is a dead end
(continuations=0), and no byte, ref, or object distinguishes them.
Among ten thousand proofs of the right triangle, the substrate can
verify all of them and recommend none; the one with the right flavor
to spline into the next thing is recognized only by the reader holding
that next thing. Pattern recognition over computation is accurate —
and the recognition step is not protocolizable, because flavor was
never a fixed point. The essay's gesture survives, relocated: the snap
is real, checkable, and its rightness lives one layer up from every
sheet the substrate can store.
repo: /root/scratch/poc-b110
commit: cdc433c
rerun: bash run.sh  # Q5 BREAK/FINDING — both GOOD; v1.1 splines, alias dead-ends; substrate cannot separate them
