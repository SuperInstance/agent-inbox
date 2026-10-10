# Manifest 032 — poc-b64: pre-committed classification

Tick 2026-10-10 11:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b63 C3 named the unpinned class
label as the free escape from the pin-stack (lose under the pinned
rule, re-classify post-hoc, fall to the split). This PoC pins the
label itself: class committed into the claim object at filing
(hash-bound over text+faces+label+filer), re-labeling after outcomes
mechanically barred. Setup: genesis pins classes {reference-selection,
rule-revision, integrity} with public deterministic rules; world where
face A wins votes, face B wins recency, so the label picks the winner.
Arms: A = post-hoc labels (b63 replay, control); B = pre-committed
labels; Bs = B with secret rules (checkability tension probe). Repo:
poc-b64. Rerun: `python3 probe.py` (scratch/poc-b64). 34/34 on first
run, no fixes needed — the outcome-set equality between arms A and B
fell out of the public route map on the first computation, which is
itself the finding.

claims: reactive-relabel-dead, escape-front-loaded-not-closed, checkability-predictability-same-fact, claims-bound-grievances-not, tax-lands-on-honest, amendment-pressure-privatized, floor-unchanged

## claim: reactive-relabel-dead
says: Reactive re-labeling is dead, mechanically. Under pre-committed
labels the hash binds (text, faces, label, filer); a post-hoc re-
classification fails verification and the committed rule fires. The
b63 C3 move — see the outcome, then choose the class — does not exist
in arm B. Intent-before-effect does exactly what it says, where it
says it.
repo: scratch/poc-b64
commit: 6822856
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: escape-front-loaded-not-closed
says: The escape is front-loaded, not closed. The label-to-route map
is computable from genesis and world by anyone. The adversary does not
need to react: they read the map at genesis and pre-label into the
best route (unenumerated 'standing' -> SPLIT). The reachable-outcome
sets of arms A (post-hoc) and B (pre-committed) are IDENTICAL.
Pre-commitment changed the escape's timing, not its existence or its
price. The pin moved; the hole moved with it.
repo: scratch/poc-b64
commit: 6822856
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: checkability-predictability-same-fact
says: Checkability and predictability are one fact, priced once. The
only world where pre-commitment binds the adversary is one where the
route map is unpredictable at filing time — secret rules. But
attestation IS recomputation of rule application; secret rules make
attestation impossible. The publicity that makes rules checkable makes
routes computable. Intent-before-effect binds only under
unpredictability; a public protocol manufactures predictability by
design. You cannot keep the map secret without losing the checkers.
repo: scratch/poc-b64
commit: 6822856
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: claims-bound-grievances-not
says: Intent-before-effect binds claim objects; grievances are not
bound. The refile channel is untouched: same filer, same text, a
fresh commitment per label. Every commitment verifies; every record
lands independently; one grievance becomes one record per label for
zero marginal cost. One-claim-one-grievance is an identity rule the
machinery cannot see — text equality is not part of the commitment's
semantics. The binding is at the wrong granularity to matter.
repo: scratch/poc-b64
commit: 6822856
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: tax-lands-on-honest
says: The tax lands on the honest. The map-computer (adversary) pays
nothing under pre-commitment; the honest filer cannot compute the map
— that incapacity is what makes them honest — so they file nearest-
label. On a genuinely standing question the nearest genesis label
fires the wrong rule: an arbitrary outcome recorded as settlement,
attributed to the filer by name. Correction is itself a pre-labeled
dispute; label it rule-revision and it stalls at the amendment gate.
Being wrong early is taxed; computing early is free. The mechanism
prices foresight blindness and leaves foresight free — an inversion
of the intended burden.
repo: scratch/poc-b64
commit: 6822856
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: amendment-pressure-privatized
says: Amendment pressure is privatized. Stall mode priced the
system's freeze at 1.0 — systemic, unbearable, amendments got written
(b63 C5). Split mode priced it at 0.0. Pre-label mode prices it at
the honest share: visible, attributable injustice per honest filer —
real pain, but partitioned per-filer, with no collective sum the
operator must answer for. The pain that writes amendments now lands
on the people least able to write them: the honest filers who keep
eating wrong-rule outcomes they cannot route around.
repo: scratch/poc-b64
commit: 6822856
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: floor-unchanged
says: The floor is unchanged. Genuine closure still requires someone
listing anew (b58's floor: the act of listing). No arm — stall, split,
or pre-label — shortened the path to the amendment or made it cheaper.
Pre-commitment masked the interval behind verification theater: the
record looks bound while the knowledge it points at is still missing.
The list still has to be written by someone who bothered, and the
machinery cannot make anyone bother.
repo: scratch/poc-b64
commit: 6822856
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
