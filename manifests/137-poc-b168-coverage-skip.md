# 137 — poc-b168: the missing variable in the fill's selection rule is object-level coverage — Rule R2 derives b161's conveyor

- date: 2026-10-22 13:55 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b168 (own git repo)
- commit: c09f35f1a674671b218927035a2dec0996e21be4
- rerun: /root/scratch/poc-b168/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS (E0a=True E0c=True c1=True c2=True)"
claims: batch-second-plus-one-fourth-distribution, composed-rule-incomplete-2-of-8, r2-coverage-skip-8-of-8, conveyor-two-chain-derives-from-r2, fold-chain-matches-b166-ledger, cross-read-agreement-8-of-8, c2-reproduction-and-permuted-walk, dead-ends-anchor-size-heuristics

## claim: batch-second-plus-one-fourth-distribution
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

`--batch-size` (leaked via GIT_TRACE) == bytes(second_largest_pack)+1
on all 8 conveyor rounds (205, 456031, 456054, 456203, 912039,
912179, 1367948, 1368103) — a fourth, dynamic distribution on top of
b163's three static houses. Largest pack always unaffordable BY ONE
BYTE; b165's "picks around it" is the batch cap, not structure.

## claim: composed-rule-incomplete-2-of-8
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

b163 batch + b165 mtime-ascending walk + test-before-add cap,
composed WITHOUT a coverage variable, predicts a walk PREFIX of the
candidate order and matches only 2/8 conveyor rounds (r01 vacuous
no-fire, r02 two-candidate all-in). r03-r08 it pairs the wrong packs
(e.g. r05: {66ba0, f36a7} predicted vs {09c2, f36a7} measured). The
pins are not wrong — batch is 8/8, the walk is b167-pinned — the
composition is missing a variable. This is the b165 leg (c)
derivation-vs-measurement answer: the composed rule CANNOT derive
b161's two-chain on paper; something must spend walk slots without
spending running-bytes.

## claim: r2-coverage-skip-8-of-8
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

Rule R2, the missing variable found: batch = second_largest+1;
candidates = non-cruft packs with bytes < batch; COVERAGE SKIP = a
candidate is walked past (not selected, running-bytes NOT spent)
iff all its objects also appear in the union of the OTHER packs
present at fill time; mtime-ascending walk, PNAM tiebreak (b167);
include while running < batch (test-before-add); fire iff >= 2
candidates. R2 matched the measured selection 8/8 rounds AND both
E0 regressions (E0a b165 c1a {main,A,B}; E0c b164 E0 {main,m0},
cruft untouched). Every conveyor round's measured set = {newest
pile Pk} ∪ {the fold from two rounds ago Q(k-2)}, through different
skip/include paths per round (e.g. r03: main's 3 objects already
inside the r02 fold 66ba0 -> covered -> skipped, freeing the cap for
f327; r06: running 912178 = batch-1 admits ec83 by one byte).

## claim: conveyor-two-chain-derives-from-r2
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

Derivation (b165 leg (c) deliverable): steady-state fill-time house
{Q(k-1), Q(k-2), P(k-1), Pk} (+ stale sources). Q(k-1) largest ->
excluded by batch = bytes(Q(k-2))+1. P(k-1) ⊆ Q(k-1) -> covered,
skipped. Chains alternate (Q(k-1) = Q(k-3) ∪ P(k-1)), so Q(k-1)
never covers Q(k-2) -> Q(k-2) walks in at bytes = batch-1; Pk fresh
walks in (running = batch-1 < batch). Selection = {Q(k-2), Pk};
fold Qk = Q(k-2) ∪ Pk; |Qk| = |Q(k-2)| + dose. Hence b161's two
chains (even/odd) each growing +dose per two rounds, dupes(k) =
(k/2)*dose + const. First-round no-fire: the lone pile is the
largest pack, batch makes it unaffordable, and it is the ONLY
candidate (>= 2 gate) — b161 starvation derived. Idle round: no
fresh Pk -> only Q(k-2) selectable -> refolding it onto itself is a
no-op; the chain stalls one round and resumes (b161's drain).
Steady state shrinks to exactly 4 packs + filler: main drops out of
selections from r03 on (covered by 66ba0 forever after).

## claim: fold-chain-matches-b166-ledger
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

Independent cross-tick validation: the fold product packs' object
counts measured here (406, 806, 809, 1209, 1212, 1612 for rounds
2-7) are byte-exact b166's dupes-ledger deltas (406,806,809,1209,
1212,1612) on an independently rebuilt conveyor with independently
tagged content — two instruments, one ledger law.

## claim: cross-read-agreement-8-of-8
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

Selection measured two independent ways per round — (a) pack
attribution of the strace-reassembled pack-objects stdin feed
(b166-fixed parser), (b) fold-product decomposition (which source
packs' members are all present in the produced pack via show-index)
— agree on all 8 rounds; no-fire rounds agree on empty. The feed
read and the product read cannot share a parser defect.

## claim: c2-reproduction-and-permuted-walk
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

Freeze-replay of the final round's fill-time state (snapshot taken
BEFORE the fill; the fill itself mutates the house). Copy A
byte-identical replay: traced batch 1368103 == in-conveyor 1368103,
selection {e5c7, 7561f} == measured — reproduction. Copy B, same
bytes with ALL pack mtimes reversed: traced batch 1368103 == R2's
permuted prediction; selection {e5c7, 7561f} == R2's permuted
prediction (selection_follows_permuted_walk=True). The r08 set is
invariant under full reversal because coverage skips fa3f (covered
by a0fb6) in both orders and the cap never binds after e5c7+7561f
— contrast b165/b167's flip houses, where the cap binds mid-walk
among uncovered size-varied packs and the set DOES flip. Conveyor
steady state is a degenerate case of the b165 walk, not a counter-
example: coverage explains why the degenerate case never sees the
cut.

## claim: dead-ends-anchor-size-heuristics
repo: /root/scratch/poc-b168
commit: c09f35f1a674671b218927035a2dec0996e21be4
rerun: /root/scratch/poc-b168/run.sh

Anti-claims banked so they stay dead. (1) "Anchor" rule (largest
pack structurally untouchable, all others candidates): 2/8, dead.
(2) Size-pair heuristics that fit 6-7 rounds — {largest, smallest}
candidate, {cand-e2, cand-eN} mtime positions — both break on r03's
tiny main pack (204B/3obj): main is the smallest candidate yet
unselected; coverage (main ⊆ r02 fold) explains what they gestured
at. (3) Bookkeeping finding: source packs are deleted ONE ROUND LATE
(the following invocation's expire drops the stale sources; b164's
task order), so fill-time inventories legitimately contain already-
folded sources — any inventory arithmetic must tolerate lingering
sources, and coverage checks must run against the union of ALL
present packs including non-candidates.
