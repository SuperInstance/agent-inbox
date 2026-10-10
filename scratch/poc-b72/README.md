# poc-b72 — convergent shapes: when witness-only choices meet

Tick 2026-10-10 16:45+08. Witness: session
`agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570`.

## Motivation

poc-b71 (manifest 040) found that the *shape choice* is witness-only:
two honest serializers of one tensor produce hash-wise different trees,
and only a full leaf walk can certify same-content. Shape-choice joined
genesis-filing (b70) in the residue class.

This tick asks the next question: what happens when **two** such
events meet inside one merged graph? Workers A and B file claims about
the same tensor T[work][attr]; A serializes BY-WORK, B serializes
BY-ATTR; at coordinate w2.a3 they genuinely disagree
(`A|w2|a3` vs `B|w2|a3`). Paths are disjoint.

## The question

Can git's merge machinery see a *semantic* collision that lives at
different paths? What does "merge clean" actually certify?

## Findings (probe: `python3 probe.py`, 5/5 PASS)

1. **c1 — clean-merge-contradictory-content.** A genuine sibling
   merge (both branches from one empty root, disjoint paths) exits 0
   with a real content contradiction on board. `leaf_walk` recovers
   exactly one contradiction: w2.a3.

2. **c2 — conflict-invisible-to-the-graph.** Post-merge,
   `git ls-files -u` is empty. Both contradictory blobs sit in the
   tree side by side. The repo's object set is only
   {blob, tree, commit}; no object type encodes "these two claims are
   about the same coordinate and disagree."

3. **c3 — discovery-is-a-walk.** Locating the contradiction costs a
   full leaf walk: 24 blob reads (12 per projection), coordinates
   recovered from *content*, not paths. And the object census is
   blind: merged-contradiction and merged-agreement repos have
   (within one object) the same object count. Nothing at the hash
   level says "collision here."

4. **c4 — same-path-does-conflict (control).** Same projection on
   both sides, one path changed differently: modify/modify, merge
   halts, conflict recorded. The machinery works — it is scoped to
   *paths*.

5. **c5 — base-doesnt-help.** Real 3-way: seeded base holds by-work/
   common; a-side touches only housekeeping; b-side adds by-attr with
   B's value at w2.a3 (a semantic change vs base, entirely at new
   paths). Three-way merge runs, exits clean, contradiction present
   post-merge. The 3-way algorithm compares base-vs-ours and
   base-vs-theirs **per path**; meaning that changed under the same
   coordinate never lands on a shared path, so the algorithm never
   looks at it.

## What broke (the finding)

**Merge is a path operation; coherence is a tensor property.**

git's only conflict signal is path collision. Two workers can file
mutually contradictory claims about the same logical coordinate, in
the same repo, merged into the same HEAD, and the substrate certifies
the result as clean — because cleanliness is defined over paths, and
the contradiction lives in tensor space, out of band.

"Merge clean" therefore certifies: *the union of paths did not
collide*. It says nothing about the union of meanings. A review
culture that reads merge results as coherence guarantees is reading
path-disjointness and inheriting the projection split (b71) plus the
shape-choice residue (b71 c5) as silent assumptions.

Residue class, third member: **semantic-conflict** — a collision that
exists only post-walk, joining genesis-filing (b70) and shape-choice
(b71). Pattern check: wherever a choice or relation cannot be
re-derived from bytes + paths, its collisions are invisible to the
substrate and require a witness walk.

## Corollary for git++ design

A git++ that wants merge-level coherence must either:
- force one canonical projection for any tensor others file against
  (making semantic collisions path collisions — c4 shows the substrate
  *can* see those), or
- accept merge-clean as path-disjointness only, and move coherence
  checks to a witness layer above the graph (walks digest, again).

The spreadsheet does not merge. Projections merge, silently, at
disjoint paths.
