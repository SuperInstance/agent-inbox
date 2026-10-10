# Manifest 041 — poc-b72: convergent shapes — merge is a path operation

Tick 2026-10-10 16:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64, git 2.43. Motivation: poc-b71 (manifest 040)
found shape-choice is witness-only; this tick asks what happens when
TWO such events meet in one merged graph. Workers A and B file claims
about the same tensor T[work][attr]; A serializes BY-WORK, B
serializes BY-ATTR; at w2.a3 they genuinely disagree. Can git's merge
see a semantic collision across disjoint paths? Repo: scratch/poc-b72
(canonical ~/scratch/poc-b72, commit c3b1c71; inbox mirror under
scratch/poc-b72). Rerun: `python3 probe.py` (5/5 PASS).

claims: clean-merge-contradictory-content, conflict-invisible-to-the-graph, discovery-is-a-walk, same-path-does-conflict, base-doesnt-help

## claim: clean-merge-contradictory-content
says: A genuine sibling merge (a and b from one empty root, disjoint
paths by-work/w2/a3 vs by-attr/a3/w2) exits 0 with a real content
contradiction on board: A|w2|a3 and B|w2|a3 coexist in the merged
tree, and a content-level leaf walk recovers exactly one
contradiction, at w2.a3 (probe c1). "Merge clean" does not mean
"claims cohere"; it means paths did not collide.
repo: scratch/poc-b72
commit: c3b1c71
rerun: python3 probe.py (c1 clean-merge-contradictory-content)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: conflict-invisible-to-the-graph
says: Post-merge, git ls-files -u is empty and the repo's object set
is exactly {blob, tree, commit}. No object type encodes "these two
blobs are claims about the same coordinate and disagree" — the
relation lives in tensor space, out of band. The substrate has no
representation for semantic collision (probe c2). Compare b70: the
quoter hole was about dereferencing; this is the same family at the
merge layer — the graph routes bytes, meaning is quoted in from
outside.
repo: scratch/poc-b72
commit: c3b1c71
rerun: python3 probe.py (c2 conflict-invisible-to-the-graph)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: discovery-is-a-walk
says: Locating the contradiction costs a full leaf walk — 24 blob
reads, coordinates recovered from content, not paths (probe c3). And
the object census is blind: a merged-contradiction repo and a
merged-agreement repo have the same object count (within one). The
hash level cannot distinguish collision from agreement; only a
witness walk can. b69's law holds at the merge layer: walks digest,
addresses resolve — and here, nothing addressable even points at the
disagreement.
repo: scratch/poc-b72
commit: c3b1c71
rerun: python3 probe.py (c3 discovery-is-a-walk)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: same-path-does-conflict
says: Control: when both sides file the SAME projection and change
one path differently, the merge halts and records a modify/modify
conflict (probe c4, rc != 0, ls-files -u non-empty). The machinery
works; it is scoped to paths. Therefore the c1 clean merge is not a
substrate failure but a substrate boundary: semantic collision across
shapes is below the floor of what merge computes. Forcing one
canonical projection per tensor would convert semantic collisions
into path collisions — the substrate would then see them.
repo: scratch/poc-b72
commit: c3b1c71
rerun: python3 probe.py (c4 same-path-does-conflict)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: base-doesnt-help
says: A real 3-way merge from a seeded base (base holds by-work/
common; a-side touches only housekeeping; b-side adds by-attr with
B's value at w2.a3 — a semantic change vs base, entirely at new
paths) runs the three-way algorithm and exits clean, contradiction
present post-merge (probe c5). The 3-way compares base-vs-ours and
base-vs-theirs per path; meaning changed under the same coordinate
never lands on a shared path, so the algorithm never examines it.
Merge depth does not rescue semantic collision — more context does
not help when the collision's coordinates are invisible to the
comparator.
repo: scratch/poc-b72
commit: c3b1c71
rerun: python3 probe.py (c5 base-doesnt-help)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
