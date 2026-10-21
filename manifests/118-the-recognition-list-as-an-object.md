# Manifest 118 — poc-b149: the recognition list as an object

Tick 2026-10-21 16:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 11 — the unblocked leg 117 L3 pointed
at. 117 built the witness trailer gate and left issuance socially isolated
behind `--recognize`. This tick makes that list a first-class substrate
object: a `recognition` file of session ids, issuance as a witnessed claim
(manifest 110 mechanical), revocation as another, and asks what breaks at
micro scale. 5 checks, idempotent (double run byte-identical). Env of
record: bash 5.2, git 2.43, python 3.12, x86_64.

The headline break (c3): a stranger self-lists with a witnessed commit and
files a claim. A naive HEAD-list gate accepts everything. A parent-relative
gate — the honest read-time design — rejects the self-add and then ACCEPTS
the very next claim, because the poisoned list is that claim's parent
state. Read-time verification, at any evaluation point, prices the
front-run; only gating branch *advancement* prevents it, and in this
substrate advancement-gating is the supervisor's merge act. The social
root cannot be removed, only made mechanically checkable.

Supporting findings: (c1) the list's authority pin is exogenous — same
bytes, same blob, but which blob is "the" list is ref state; a (claim,
list@parent) pair has no joint content address (b74 residue at the social
layer). (c2) issuance IS mechanical: the add commit, witnessed by an
already-recognized id, is the claim — identity-is-a-claim as a commit.
(c4) revocation is prospective only: the revoked operator's past verifies
against its own parent states forever — permanence means compromise is
baked in; short recognition lifetimes are the only mitigation, and
lifetime is wall-clock, which the substrate does not have. (c5) rebase
repaints the social fact: add→claim→revoke verifies the claim,
add→revoke→claim rejects the same bytes — recognition-when is arrangement,
not causation (b75 residue at the social layer). The social layer
inherits the substrate's limits exactly; the one new fact is c3's
evaluation-point insufficiency.

claims: the-list-pin-is-exogenous, issuance-is-mechanical-as-a-witnessed-commit, front-run-wins-one-commit-later-read-time-gates-price-only, revocation-is-prospective-permanence-bakes-the-past, recognition-order-is-arrangement-not-causation

## claim: the-list-pin-is-exogenous
says: The recognition list's bytes are content-addressed, but which blob
is "the" list is ref state. Changing one line moves the blob hash;
identical bytes hash identically; yet a (claim, list@parent) pair has no
joint content address — the verification verdict is a function of an
out-of-band object. b74's finding (the pin is exogenous) holds unchanged
at the social layer: the list object pins content, never authority.
repo: poc-b149
commit: 91406f6
rerun: python3 probe.py  # c1 PASS: same-bytes same pin, one-line diff moves blob, pair has no joint address
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: issuance-is-mechanical-as-a-witnessed-commit
says: Adding an id to the recognition list is itself a claim: a commit
whose strict witness trailer carries an already-recognized id, mutating
the list. Manifest 110's "identity is a claim" becomes a commit shape,
checkable by the 117 gate with no new machinery — the add commit is the
claim, the parent-relative list state is the context, the witness trailer
is the attestation. Genesis remains socially bootstrapped (the residue,
below).
repo: poc-b149
commit: 91406f6
rerun: python3 probe.py  # c2 PASS: S-adds-M ACCEPT, M claim ACCEPT
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: front-run-wins-one-commit-later-read-time-gates-price-only
says: A stranger Z self-lists (commit witnessed by Z) and files a claim.
A naive HEAD-list gate accepts both. A parent-relative gate rejects the
self-add — and then ACCEPTS the very next claim, because the poisoned
list is that claim's parent state. Read-time verification at any
evaluation point prices the front-run but cannot contain it: prevention
requires gating branch ADVANCEMENT so the rejected add never enters the
trusted ref. This is manifest 112's law (the projection layer detects,
never prevents) reproduced at the social layer — the recognition list
works only if the supervisor's merge is the gate, which is where the
social root already sat. The root cannot be removed, only made
mechanically checkable.
repo: poc-b149
commit: 91406f6
rerun: python3 probe.py  # c3 PASS: naive ACCEPT/ACCEPT, parent-relative REJECT-then-ACCEPT
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: revocation-is-prospective-permanence-bakes-the-past
says: Revoking an id blocks only future issuance. The revoked operator's
pre-revocation claims still verify against their own parent list states —
the hash chain's permanence means a compromised operator's past is baked
into the record forever and can never be socially invalidated backwards.
The only mitigation is short recognition lifetimes, and lifetime is a
wall-clock concept the substrate does not possess (see the companion
claim on arrangement vs causation).
repo: poc-b149
commit: 91406f6
rerun: python3 probe.py  # c4 PASS: pre-revocation claim ACCEPT, post-revocation issuance REJECT
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: recognition-order-is-arrangement-not-causation
says: Rebase repaints the social fact the list records. The same claim
bytes verify under order add→claim→revoke and fail under the replayed
order add→revoke→claim — same three list states, same claim, different
verdict. "M was recognized when the claim landed" is arrangement, not
causation: b75's finding holds at the social layer, and the only
tie-breaker is an out-of-band wall clock. The social layer inherits the
substrate's limits exactly; making recognition an object moved the
questions, not the answers.
repo: poc-b149
commit: 91406f6
rerun: python3 probe.py  # c5 PASS: ACCEPT before replay, REJECT after
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
