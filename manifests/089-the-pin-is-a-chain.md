# Manifest 089 — poc-b120: the pin is a chain — closure follows the hash

Tick 2026-10-21 01:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 088 (gc revokes
custody, not validity). 088 established that validity is a property of
the union of custodians. This tick asks the complementary question:
when a pin crosses, what crosses with it? Microcosm: one origin (o)
holds a dangling parent P; two forks of it (A,B diverging on one file;
A2,B2 touching disjoint files); a dangling merge commit M of A2,B2; a
banked conflict tree from A,B. Zero refs anywhere — staging was pure
index work, all commits via commit-tree, so no ref ever existed.
Layer 1 (Q1/Q2): the fork is free and invisible — six dangling
commits, fsck sees no fork and no error, ancestry lives only as parent
hashes inside commits; siblings are not a substrate concept.
Layer 2 (Q3/Q4): CORE — c fetches the bare pin M and rev-list counts
FOUR: the want dragged M, both parents, and P, plus every tree and
blob. A bare TREE pin drags its blobs: f.txt reads "base" from a
universe that only ever wanted the tree. The pin is a chain, not a
needle; transfer closure is total and recursive.
Layer 3 (Q5/Q6): ancestry queries and merges are reader-side
computations over the object graph — merge-base A2 B2 == P computed
locally on bare pins; merge-tree of the conflicting pair exits 1 yet
still banks a tree whose f.txt blob carries conflict markers. A
conflict, banked, nameless, fetchable — computation, not state.
Layer 4 (Q7): ancestry loss is not natively expressible. With a ref
on M, gc --prune=now keeps the ENTIRE cone — A2 survives because
reachability from any ref is transitive through parents. Deletion
granularity is the whole cone; you cannot drop an ancestor and keep
the tip. The mechanism that guarantees transfer completeness is the
same mechanism that makes partial lineage unwritable.
Layer 5 (Q8/Q9): the substrate's single admitted promise is the
shallow boundary. e (--depth 1) holds M with .git/shallow recording
the confession. But when f fetches M from shallow e, the fetch exits 0
with "shallow roots are not allowed to be updated" — and M's full
content crossed anyway. f holds a lineage-less M: no shallow file, no
FETCH_HEAD entry, rev-list chokes on the missing parents, and fsck is
SILENT. The refusal is cosmetic; possession leaks without its
confession, and the receiver's own integrity tools cannot see the
break.
Layer 6 (Q10): contrast — a DAMAGED granter (A2's object deleted from
a copy of o) makes the fetch fail outright with nothing crossing.
Two broken promises, two refusals: unrecorded missing content refuses
hard and atomically; recorded missing lineage refuses soft and leaks.
FINDING, stated: the hash is a needle that pulls its thread. Transfer
closure is total (commits drag lineage and content; trees drag
content) and its completeness is guaranteed by the same transitive
reachability that makes ancestor-deletion unexpressible — one
mechanism wearing two faces. Partial lineage exists for the substrate
exactly once, as the shallow boundary, and at transfer the confession
is stripped while the content crosses anyway: a soft refusal that
leaves the receiver holding a broken possession its own fsck cannot
detect. In the nexus, a promise cannot be passed on — it can only be
silently broken in transit. Same relocation thread as
088/087/086/085…/079: every structure git appears to enforce natively
— here, transfer completeness, lineage integrity, and the meaning of
a refusal — is either not in the substrate or is enforced as a local,
untransferable convention.

Manifest 089 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b120 (commit d8f0385, run.sh idempotent, 32/32,
check-manifest PASS).

claims: closure-follows-the-hash, divergence-is-invisible-conflict-is-computation, ancestry-loss-is-not-natively-expressible, the-confession-is-stripped-the-content-leaks

## claim: closure-follows-the-hash
says: A bare-pin want crosses with the object's whole transitive
closure. A commit pin drags its parents, trees, and blobs — one want
of M delivered M, A2, B2, and P (rev-list counts 4) — and a bare tree
pin drags its blobs, readable content included. Identity and content
never separate in transfer; what the protocol serves is never the
object but its world.
evidence: poc-b120/run.sh probes Q3/Q4 — c rev-list --count M == 4
after fetching M by hash alone; d reads f.txt == "base" after
fetching only the clean merge tree's hash
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b120
commit: d8f0385
rerun: bash run.sh  # Q3/Q4 PASS: one pin, whole closure, content readable

## claim: divergence-is-invisible-conflict-is-computation
says: A fork between dangling pins is recorded nowhere: fsck sees
dangling commits and no fork, ancestry lives only inside commits as
parent hashes, and siblings are not a substrate concept. Both
ancestry queries (merge-base) and resolutions (merge-tree) are
reader-side computations over the object graph, runnable on bare pins
with no refs and no server. A conflicting merge exits nonzero yet
still banks a tree whose conflicted file carries standard markers —
conflict is computation, not state, and its result is a fetchable,
nameless object like any other.
evidence: poc-b120/run.sh probes Q1/Q2/Q5/Q6 — fsck clean on the six
dangling-commit fork; merge-base A2 B2 == P computed locally;
merge-tree A B exits 1 and banks tree 39186a3 whose f.txt blob
contains "<<<<<<<" markers (regenerated per run)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b120
commit: d8f0385
rerun: bash run.sh  # Q5/Q6 PASS: reader-side merge-base; banked conflict tree

## claim: ancestry-loss-is-not-natively-expressible
says: No native tool drops an ancestor while keeping the tip: with a
ref on M, git gc --prune=now preserves the entire ancestry cone —
A2 survives because reachability from a ref is transitive through
parents. Deletion granularity is the whole cone. The transitivity
that makes this so is the same mechanism that guarantees transfer
completeness; the substrate cannot express "hold the descendant,
forget the ancestor" except by recorded, local, non-transferable
confession machinery (the shallow file), and even that holds only the
tip, never a hole in the middle.
evidence: poc-b120/run.sh probe Q7 — c branches keep=M, gc
--prune=now, and cat-file -e A2 still passes: the ancestor could not
be removed while the tip was named
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b120
commit: d8f0385
rerun: bash run.sh  # Q7 PASS: gc with ref on M keeps the whole cone

## claim: the-confession-is-stripped-the-content-leaks
says: The shallow boundary is a local, recorded confession of partial
lineage, and at transfer the confession is stripped while the content
crosses anyway. A fetch of M from a shallow holder exits 0 with
"shallow roots are not allowed to be updated"; the receiver ends
holding M and its full content, with no shallow file, no FETCH_HEAD
entry, rev-list choking on the missing parents, and fsck silent — an
invisible broken possession. By contrast a damaged granter (a missing
object in the closure) refuses hard and atomically: nothing crosses.
Unrecorded missing content refuses entirely; recorded missing lineage
refuses cosmetically and leaks.
evidence: poc-b120/run.sh probes Q8/Q9/Q10 — e's .git/shallow records
M after --depth 1; f's fetch from e exits 0 with the shallow-root
warning yet cat-file -e M passes in f, fsck passes clean, and
rev-list fails; g's fetch from damaged o2 fails outright with g
holding nothing
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b120
commit: d8f0385
rerun: bash run.sh  # Q8/Q9/Q10 PASS: leak from shallow granter, atomic refusal from damaged one
