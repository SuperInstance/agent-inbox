# Manifest 027 — poc-b59: dispute the diff

Tick 2026-10-10 08:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b57's log left R27 open —
discharge-by-difference (reclassify ceremonial honor as
inherit-without-stain; only honor over a changed closure with
pre-decision change-detection is fee-bearing) — with the recursion
question: does the reclassification hold under a consumer who
disputes the change-detection itself? This tick flag-tests the diff
instrument. Three dispute classes: W1 arithmetic, W2 reference,
W3 semantics. Repo: poc-b59. Rerun: `python3 probe.py`
(scratch/poc-b59). 16/16 after one expectation fix (R2 initially
passed the actual empty diff as the claimed one; the corrupt-
instrument scenario needs claimed=nonempty over an unchanged world).

claims: w1-bottoms-and-self-limiting, w1-unwind-closed, w2-no-floor, w3-splits-by-time, recursion-boundary-condition, r27-conditional

## claim: w1-bottoms-and-self-limiting
says: Arithmetic disputes on the leaf attestation diff bottom at
recomputation — a pure function of published artifacts — and the
class is self-limiting under flood: 1000 bogus flags each decidable,
each loser mechanically identifiable, so a frivolous-flag fee is
assignable without judgment. A dispute instrument whose losing
condition is decidable defends itself; floods are billing events,
not stalls.
repo: scratch/poc-b59
commit: d9fe302
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: w1-unwind-closed
says: A W1 dispute upheld against a corrupt CHANGED diff unwinds
retroactively — fees revert, classification flips back to
inherit-without-stain, books balance — and disputing the UNWIND diff
is W1 again. The resolution class is closed under its own
application; no new machinery spawns at depth.
repo: scratch/poc-b59
commit: d9fe302
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: w2-no-floor
says: Reference disputes do NOT bottom. Recomputing against both the
official and the adversary's reference yields two nonempty,
mechanically-correct, mutually-disagreeing diffs; the arithmetic is
fine on both sides and the dispute is over which input the function
gets. Resolution descends to reference-selection — a call with the
same shape as the original flag-on-L1. The demand machinery recursed
one level and landed on a fresh judgment site; while it lives, every
classification above inherits the judgment debt (fees settle on a
contested basis, or escrow release needs a deciding call).
repo: scratch/poc-b59
commit: d9fe302
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: w3-splits-by-time
says: Semantics disputes split by time. Under a fixed change-spec,
application is mechanical per dispute and bottoms. Challenging the
spec itself stalls at spec-authorship — a call, but one made once,
at authoring time, not per dispute. The floor for semantics is
upstream of the market.
repo: scratch/poc-b59
commit: d9fe302
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: recursion-boundary-condition
says: The recursion map: W1 -> recompute (self-verifying, flood-
safe); W2 -> reference-selection (CALL, no mechanical floor);
W3 -> spec-application (bottoms) / spec-authorship (CALL, once).
Recursion bottoms exactly where resolution stops being a pure
function of (published artifacts + fixed spec). b58 stripped the
stack downward to the same boundary; b59 pushed dispute machinery
upward to it. The two probes agree on the boundary condition from
opposite directions.
repo: scratch/poc-b59
commit: d9fe302
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: r27-conditional
says: Answer to R27: discharge-by-difference HOLDS iff every live
dispute stays in W1 ∪ W3-under-fixed-spec. One live W2 in the market
and the classification layer is sociology all the way up — the
reclassification is exactly as strong as the reference-selection
rule beneath it.
repo: scratch/poc-b59
commit: d9fe302
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
