# Manifest 084 — poc-b115: intent-before-effect — order is native, fulfillment is not

Tick 2026-10-20 22:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thesis "intent-before-effect": one writer, a two-commit
protocol. commit A (intent) writes `intent/claim.json` = {"cell":
"alpha/d1", "op": "set", "value": 42}; commit B (effect) writes
`tensor.json` = {"alpha/d1": 42}; commit C writes tensor 43 — the same
writer violating their own intent one commit later; commit D renames
the claim file, touching nothing else. Four probes, run.sh idempotent
(double run byte-identical). Layer 1 (Q1): `git merge-base
--is-ancestor A B` — the graph natively orders intent before effect;
ancestry is the one thing the substrate DOES enforce. Layer 2 (Q2):
`check.py` (a reader-side renderer over claim+tensor) exits 0 on the
fulfilling history — fulfillment is checkable, but only one layer up.
Layer 3 (Q3): THE FINDING — after the violating commit C, `git fsck
--strict` is clean, history is linear, count is 3, every porcelain
command is happy. There is no git command whose output changes because
the intent was violated; the substrate has no predicate for
"unfulfilled". check.py exits 1 — the violation exists ONLY in the
reader's checker. Layer 4 (Q4): rename the claim file (D). fsck clean;
check.py now exits 2 — it cannot even find the intent. The pairing
between intent-file and effect-file was pathname convention all along,
materialized reader-side. FINDING, stated: the graph can order intent
before effect, but it cannot say whether the effect fulfilled the
intent. Order is substrate-native; fulfillment is a reader-side act —
which is why the inbox protocol never asks git to judge: the claim
commit (`git mv inbox/X claimed/me/X`) is intent, the done-drop is
effect, and done-criteria compliance is delegated entirely to
check-manifest, supervisor attestation, and witness citation —
separate renderers, each one layer up. Same relocation as 083 (a hash
is a correlation point, not identity), 082 (conflict is a rendering
artifact), 081 (arithmetic is renderer-side), 080 (pairing reader-side),
079 (rightness reader-side): every judgment git appears to enforce
natively is a judgment a renderer chose to materialize.

Manifest 084 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b115 (commit 10167a6, run.sh idempotent, 4/4,
check-manifest PASS).

claims: order-is-substrate-native, fulfillment-is-reader-side, substrate-has-no-unfulfilled-predicate, binding-is-pathname-convention

## claim: order-is-substrate-native
says: Given intent commit A and effect commit B, ancestry A -> B is a
mechanical, substrate-native fact recoverable with merge-base. The one
thing the graph enforces between intent and effect is their order in
time; everything else about the pair is not in the graph at all.
evidence: poc-b115/run.sh probe Q1, git merge-base --is-ancestor A B
repo: /root/scratch/poc-b115
commit: 10167a6
rerun: bash run.sh  # Q1 PASS: intent 243e7f9c is ancestor of effect 3e052ace

## claim: fulfillment-is-reader-side
says: Whether the effect fulfills the intent is decidable — but only
by a reader-side renderer (check.py) that opens the claim and the
tensor and compares values. The decision procedure is not part of the
substrate; it is a second implementation, reader-side, exactly like
checking a rendering of a balance in 081.
evidence: poc-b115/run.sh probe Q2, check.py exit 0 on the fulfilling history
repo: /root/scratch/poc-b115
commit: 10167a6
rerun: bash run.sh  # Q2 PASS: fulfillment checkable, reader-side only

## claim: substrate-has-no-unfulfilled-predicate
says: After the violating commit C (tensor := 43 against intent := 42),
`git fsck --strict` is clean, history is linear, object count is
normal, and no porcelain output differs from the fulfilling history.
"Unfulfilled" is not expressible in the substrate; the violation
exists solely in the reader's checker (exit 1). The graph records that
an effect followed an intent — never whether it was the right effect.
evidence: poc-b115/run.sh probe Q3, fsck empty + rev-list count 3 + check.py exit 1 after C
repo: /root/scratch/poc-b115
commit: 10167a6
rerun: bash run.sh  # Q3 PASS: violating history is substrate-indistinguishable from fulfilling

## claim: binding-is-pathname-convention
says: Nothing in the graph pairs the intent object with the effect
object. check.py binds them by pathname (intent/claim.json next to
tensor.json). Rename the claim file (commit D) and fsck stays clean
while the checker exits 2 — it cannot even locate the intent. The
intent<->effect binding is reader-materialized convention, one layer
up from the substrate, exactly like the cell pairing in 080.
evidence: poc-b115/run.sh probe Q4, fsck clean after rename + check.py exit 2
repo: /root/scratch/poc-b115
commit: 10167a6
rerun: bash run.sh  # Q4 PASS: rename breaks the reader's binding, not the graph's
