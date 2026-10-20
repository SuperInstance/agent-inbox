# Manifest 064 — poc-b95: conflict is a row, not a stop — disagreement is carried, not halted; resolution is reader policy, and policy is itself a claim

Tick 2026-10-20 12:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Builds on 063 (freshness relocates risk), 062 (re-anchor economics),
060/059 (succession), 044 (intent-before-effect). The essays' line
"the spreadsheet, not the tree": in tree-world two writers touching one
canonical file halt the world (merge conflict, human required); in
sheet-world both claims are rows and the reader answers through a
stated policy. This tick builds the smallest sheet that carries a
conflict and prices what carrying costs. Six probes — baseline-fine,
loud BREAK, fix-with-harsher-ceiling, measure (trust-root count), law
(conflict is query-relative), boundary (custody vs attribute) —
6/6 green, run.sh idempotent.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: sheet-carries-conflict-baseline, reorder-flips-default-break, quorum-converges-equivocation-ceiling, policy-adds-trust-roots, conflict-lives-in-query, custody-double-spend-ordering-forced

## claim: sheet-carries-conflict-baseline
says: Machinery baseline. Sheet-world ingests two conflicting claims
(name=X-1 by fp-alice, name=X-2 by fp-bob) as append-only rows; both
verify; a last-wins reader answers X-2 and a first-wins reader answers
X-1 — no halt, no lock, both answers cheap. Tree-world contrast on the
same disagreement: two writers editing one canonical file make
git merge-file exit nonzero with a conflict marker — the substrate
stops and demands a human. Same bytes, opposite posture: the sheet
carries disagreement as data; the tree treats it as an exception.
repo: /root/scratch/poc-b95
commit: 68968f6
rerun: bash run.sh  # Q1 PASS — both rows live; tree halts with marker

## claim: reorder-flips-default-break
says: BREAK, loud. Deferral is not resolution. (a) A reader with no
policy asking "what is name" gets AMBIGUOUS(name x2) — the conflict
was carried, not solved. (b) Row signatures bind (key, value, by) but
NOT the row's position: swapping the sequence numbers verifies cleanly
on every row, and a reader whose silent default is "first row wins"
now answers X-2 where it answered X-1. Same bytes, opposite verdict —
the verdict attaches to the orderer's append order, which is app-side
state no signature covers. Every policy reader is trusting an
unsigned order unless it brings ordering authority of its own.
repo: /root/scratch/poc-b95
commit: 68968f6
rerun: bash run.sh  # Q2 PASS — AMBIGUOUS shown; reorder verifies; default flips X-1 -> X-2

## claim: quorum-converges-equivocation-ceiling
says: The fix and its ceiling. Fix: endorsement rows
(endorse:name = X-n by witness) let a quorum reader tally distinct
endorsers per value and converge on X-2 (2 > 1) with the writers'
ordering rendered irrelevant. Ceiling: witness equivocation is
invisible at signature level — W1 endorses BOTH X-2 and X-1, every
endorsement verifies under fp-w1, and no machinery objects. It surfaces
only if a reader counts votes, and even then the count needs its own
source of "who voted twice" authority. 063 Q3's notary equivocation,
one level down: the endorser is the source of the endorsement it signs.
repo: /root/scratch/poc-b95
commit: 68968f6
rerun: bash run.sh  # Q3 PASS — quorum picks X-2; W1 holds 2 valid endorsements on both values

## claim: policy-adds-trust-roots
says: The measure. Count the entities whose honesty the final answer
depends on. A last-wins reader depends on 1 root: the orderer (append
authority — the thing reorder demonstrated). A quorum reader depends
on 4: 3 witness roots + the orderer, because tallying itself reads row
order. Policy machinery does not remove conflict; it relocates it from
two writers into N witness roots plus an ordering root — the same
convex trade as 062's re-anchor curve, restated for disagreement. The
knob picks a point on the curve: orderer-trusting (1 root, reorderable)
or witness-trusting (N+1 roots, equivocation-burdened).
repo: /root/scratch/poc-b95
commit: 68968f6
rerun: bash run.sh  # Q4 PASS — 1 root vs 4 roots counted arithmetically

## claim: conflict-lives-in-query
says: The law. Conflict is not a property of the bytes. Identical sheet,
two queries: "what did fp-alice say about name" returns exactly one
row (name=X-1) and can never conflict, no matter how many rival rows
exist; "what is name" returns AMBIGUOUS(x2). The disagreement appears
and disappears with the question. Formally: a sheet has no conflict
state; conflict(C) is defined only relative to a query demanding a
single answer over a key with multiplicity > 1. Disagreement is
carried for free; singleness is what costs trust roots.
repo: /root/scratch/poc-b95
commit: 68968f6
rerun: bash run.sh  # Q5 PASS — by-alice query unique; value query AMBIGUOUS, same bytes

## claim: custody-double-spend-ordering-forced
says: Boundary. Not all conflicts are the same class, and the sheet can
tell them apart syntactically. Two rows claiming successors of the same
source pin (succ: R->T1 by alice, succ: R->T2 by bob) expose a
duplicated source under a split — a shape attribute rows never have.
Custody conflicts are ORDERING-FORCED: no policy can legitimize two
successors of one pin; only an ordering authority (first-seen,
priced at quorum if the orderer is untrusted — 063 Q6) can pick.
Attribute conflicts are POLICY-FORCED: any tiebreak is as good as the
reader's reason for it. The substrate's native contribution is exactly
this classifier: carry everything as rows, flag the ordering-forced
class, leave the policy class to the reader's stated policy.
repo: /root/scratch/poc-b95
commit: 68968f6
rerun: bash run.sh  # Q6 PASS — dup source R detected; first-seen resolves R->T1; attribute rows shapeless
