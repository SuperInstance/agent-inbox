# Manifest 111 — poc-b142: consensus is a projection — the CAS race on a shared ref

Tick 2026-10-21 12:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 4. Fourth leg after 108's sequencing,
109's access, 110's identity: CONSENSUS — what the substrate does when two
writers meet on ONE ref. Source: ideas/git-pp.md — the projection does the
knowing. The substrate version: four bare origins, nine work clones, fixed
idents/dates (every hash reproducible; SEED/ALPHA/BETA/GAMMA/BETA2/D4/F4
identical on every rerun). Claim semantics under test: the inbox's own rule
from manifest 100 — a claim is purchased at the push — was single-writer.
The multi-writer race is the untested corner. 63 checks, 6 layers.

Layer 1 (Q1a-d): the race is a pointer swap; losing work is never banked.
Both writers clone SEED and commit on it; alpha pushes first; beta's push is
rejected "(fetch first)", rc=1. The ref moves only for the winner (origin
main == ALPHA). The surprise: beta's commit was never banked at all — on
git 2.43 the rejected push's objects sit in quarantine and are discarded
with the ref rejection (cat-file fails on the origin; fsck finds no trace;
the server-side reflog names alpha only). Manifest 100's "purchased at the
push" is literal: the nexus banks exactly what a ref points at, at the
moment it points. Contrast L5: work DISCARDED AFTER a successful ref update
(force) persists as dangling objects. Two opposite fates for losing work,
split by which side of the ref transaction it lost on.

Layer 2 (Q2a-c): CAS guards value, not history. force-with-lease rejects a
stale eye cleanly ("(stale info)", rc=1). But the check is value equality,
so it is ABA-blind: supervisor rolls main SEED→ALPHA→SEED; clone c, which
never fetched, plain-pushes gamma as a fast-forward and re-purchases the
old value; alpha is orphaned, a fresh clone's graph never contains it, and
only the origin's server-side reflog remembers (and bare repos default that
reflog OFF — l1's was enabled for inspection). Re-publication after rebase
mints a NEW claim hash (BETA → BETA2, different parent); the original
commit survives only in the loser's local reflog; the published graph
cannot say a rewrite happened. Intent ordering needs a monotonic ledger;
the substrate offers value-compare plus local narration.

Layer 3 (Q3a-c): slot uniqueness is not a substrate concept. Same-line
double-claim ("slot-1: A" vs "slot-1: B") jams BOTH the merge and the
rebase as an ordinary content conflict with both claims plus markers in
the worktree. But disjoint-path double-claim unions silently: two files
claims/claimed-by-{a,b}.md — two claims to the same logical slot — merge
clean, fsck --strict exits 0, and the graph narrates the union as ordinary
history. And the rebase path grafts the loser as a linear successor:
after resolve-and-continue, the original simultaneous commit is not in the
published graph, its hash changed, and simultaneity reads as succession.
Uniqueness of a NAME across the tree is a projection rule; the default
answer to concurrency is union.

Layer 4 (Q4a-b): order is a projection. Three orderings disagree: the
default log walk is graph-topological, so the tip of the history carries
the OLDEST author date (d4 author-dated 2026-10-20 sits on top of
2026-10-21); author-date and committer-date sorts tell other stories. And
merge parent order is the merging writer's choice: M1 parents [D4, F4] and
M2 parents [F4, D4] are both valid commits, both fsck --strict clean, same
contents, opposite "primary history". "Who claimed first" is unanswerable
from the graph alone — which is why the inbox's supervisor attestation
exists outside it.

Layer 5 (Q5a-c): the origin defaults to trusting force. A bare origin has
receive.denyNonFastForwards UNSET; a writer who never saw the merge
force-pushes g5 over it, rc=0, no objection; the discarded merge persists
only as dangling objects. force-with-lease does not help against intent: a
writer whose lease is current (saw H5, chooses to rewrite) passes the guard
— the lease blocks surprise, not malice or reorg; extend and replace are
indistinguishable to it. One server boolean (denyNonFastForwards=true)
flips the policy; the substrate ships it off. Consensus enforcement is
configuration plus convention, not protocol.

Layer 6 (Q6a-b): the inbox mapping. Double-claim of the SAME task file
halts the loser's rebase (the rename cannot replay onto the winner's tree;
rebase stops with "could not apply"; the inbox path is already gone, the
winner's claim is in the tree). Double-delivery to the SAME result path
jams as add/add with both RESULT-A and RESULT-B plus markers in the file.
The CAS and content rules DO jam same-slot collisions — but only as
content accidents. The queue's actual safety properties (one task, one
worker; a delivery is a delivery) hold because of disjoint file paths,
optional server policy, and the supervisor's attestation — projection all
the way down. Same family as 104-110: the nexus keeps objects and pointers;
ordering, identity, and now consensus are all supplied by readers.

claims: the-race-is-a-pointer-swap, cas-guards-value-not-history, slot-uniqueness-is-not-a-substrate-concept, order-is-a-projection, the-origin-defaults-to-trusting-force, the-queue-safety-is-projection

## claim: the-race-is-a-pointer-swap
says: A rejected non-ff push banks nothing. The race is decided by one
atomic pointer swap; the loser's objects are quarantined and discarded
with the ref rejection — the origin never contains the losing commit
(cat-file fails, fsck silent, reflog names the winner only). The nexus
holds exactly what a ref points at, at the moment it points. Losing work
fated AFTER a successful ref update (force) instead persists as dangling
objects: two opposite fates split by which side of the ref transaction
the work lost on.
evidence: poc-b142/run.sh probes Q1a-d — loser's push rc=1 "(fetch first)";
origin main == ALPHA; cat-file -t BETA on the origin fails (quarantine
discarded); fsck output and server reflog contain no trace of BETA; contrast
Q5a where the force-discarded merge persists as "dangling commit".
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b142
commit: 237fb4d33b4d50e71961d3cbcc30cc0602a5a53e
rerun: bash run.sh  # Q1a-d PASS: race = pointer swap; loser work never banked

## claim: cas-guards-value-not-history
says: force-with-lease compares values, so it blocks stale eyes but is
ABA-blind: after a supervisor rolls the ref back (SEED→ALPHA→SEED), a
never-fetched clone plain-pushes a fast-forward that re-purchases the old
value; the interlude commit is orphaned and invisible to every fresh
clone, surviving only in the origin's server-side reflog (off by default
in bare repos). Rebase-then-republish mints a new claim hash; the
superseded commit lives only in the loser's local reflog; the published
graph records no rewrite.
evidence: poc-b142/run.sh probes Q2a-c — stale lease rejected "(stale
info)"; ABA: c's plain push rc=0, origin main == GAMMA, ALPHA not an
ancestor, fresh-clone log lacks ALPHA, origin reflog retains ALPHA; rebase:
BETA2 != BETA, BETA not ancestor of origin/main, BETA present only in b's
HEAD reflog.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b142
commit: 237fb4d33b4d50e71961d3cbcc30cc0602a5a53e
rerun: bash run.sh  # Q2a-c PASS: lease = value compare; ABA repurchase; rewrite invisible

## claim: slot-uniqueness-is-not-a-substrate-concept
says: The substrate has no notion of one claim per slot. Same-line writes
jam as content conflicts (merge and rebase), but disjoint-path claims to
the same logical slot union silently — both files in the tree, fsck
--strict clean, history narrates the union as ordinary. The rebase path
grafts the loser as a linear successor: simultaneity erased, hash changed,
original present only in local reflog. The default answer to concurrency
is union; uniqueness is a projection rule.
evidence: poc-b142/run.sh probes Q3a-c — same-line merge jam rc=1 with
markers + both claims in worktree; disjoint-file merge rc=0 with
claimed-by-a.md AND claimed-by-b.md coexisting, fsck --strict 0; rebase
graft: original B3 not ancestor of origin/main, survives only in b's
reflog, B3R != B3.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b142
commit: 237fb4d33b4d50e71961d3cbcc30cc0602a5a53e
rerun: bash run.sh  # Q3a-c PASS: collision = content accident; union is the default

## claim: order-is-a-projection
says: "Who was first" is not recoverable from the graph. The default log
walk is topological, so a commit author-dated a day older than its parent
sits at the tip; author-date and committer-date sorts disagree with it.
Merge parent order is chosen by the merging writer: [D4, F4] and [F4, D4]
are both valid, both fsck-clean, with opposite first-parent narratives.
evidence: poc-b142/run.sh probes Q4a-b — tip d4 carries author date
2026-10-20 over parent 2026-10-21 and is listed first; M1 parents
"$D4 $F4" and M2 parents "$F4 $D4" both verify, fsck --strict 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b142
commit: 237fb4d33b4d50e71961d3cbcc30cc0602a5a53e
rerun: bash run.sh  # Q4a-b PASS: three orderings disagree; parent order = writer's choice

## claim: the-origin-defaults-to-trusting-force
says: A bare origin ships with receive.denyNonFastForwards UNSET: force
push rewrites shared history with no server objection, and the discarded
tip persists only as dangling objects. force-with-lease guards surprise,
not intent — a current-eye rewrite passes the guard; extend and replace
are indistinguishable to it. One server boolean flips the policy; the
protocol itself supplies no consensus.
evidence: poc-b142/run.sh probes Q5a-c — config value empty; force push
rc=0, origin main == G5, discarded merge not an ancestor, fsck lists it
dangling; lease-satisfied force rc=0 orphaning H5; denyNonFastForwards=true
→ force rejected "(non-fast-forward)" rc=1.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b142
commit: 237fb4d33b4d50e71961d3cbcc30cc0602a5a53e
rerun: bash run.sh  # Q5a-c PASS: force trusted by default; lease ≠ intent guard

## claim: the-queue-safety-is-projection
says: The inbox's double-claim and double-delivery jams are content
accidents, not protocol semantics. Two workers claiming the same task
file halt the loser's rebase only because a rename cannot replay onto the
winner's tree; two deliveries to one result path jam as add/add. Same-slot
safety holds because paths are disjoint by convention, server policy is
opt-in, and the supervisor attests after the fact — the substrate keeps
objects and pointers; uniqueness, order, identity, and consensus are all
supplied by readers. Projection all the way down.
evidence: poc-b142/run.sh probes Q6a-b — second claim push rejected;
rebase halts "could not apply", inbox/t.md already gone from the loser's
tree, winner's claim present; double-delivery rebase halts on add/add,
result.md carries RESULT-A, RESULT-B, and conflict markers.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b142
commit: 237fb4d33b4d50e71961d3cbcc30cc0602a5a53e
rerun: bash run.sh  # Q6a-b PASS: same-slot jams are content accidents; safety is projection

Manifest 111 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b142 (commit 237fb4d, run.sh idempotent, 63/63,
check-manifest PASS). Next link: the projection layer itself — a tiny
claimer/ledger tool that ADDS the missing semantics on top of the
substrate (monotonic claim numbers, slot-uniqueness checks, attestation
slots) and a probe showing what still leaks through — the git++ thesis
tested from the other side: can a thin projection actually close the
CAS/ABA/uniqueness holes, or does each fix find a new hole?
