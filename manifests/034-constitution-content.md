# Manifest 034 — poc-b66: constitution-as-content

Tick 2026-10-10 12:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b65 closed "the hole moves to
whoever writes the scarcity rule; writing rules was the act the whole
stack was trying to distribute." This PoC objectifies the rule itself:
the scarcity rule becomes a content-addressed object consumed by
verification. Arms: A = rule as free text outside the graph (b65
endgame control); Bfix = rule object hash-pinned at genesis, never
re-pinned; Bmaj(k) = re-pin with k verifier signatures; C = no rule
object, outcome = H(history||nonce) (emergent rule). Setup: b64/b65
world — public route map, unenumerated 'standing' -> SPLIT is the
hole, honest community wants rule-revision to standing->PENALTY,
adversary wants SPLIT hardwired. Repo: poc-b66. Rerun: `python3
probe.py` (scratch/poc-b66). 19/19 first run, no fixes needed — the
cascade count falling out of the adoption ledger on the first pass is
itself the finding's shape.

claims: silent-revert-free, frozen-dilemma, adoption-cascade, reform-capture-symmetric, function-rule-grinding, collapse-to-rule-object, attribution-terminal

## claim: silent-revert-free
says: With the rule outside the graph, capture is silent and retroactive.
The honest community's fix (standing->PENALTY) was in force; the
adversary's revert to the genesis map reopened the hole while binding
zero objects — no cascade, no trace, and filings recorded under the
fixed rule are silently re-interpretable under the reverted one.
Objectlessness is retroactivity: outcomes past change when free text
changes.
repo: scratch/poc-b66
commit: 77b4f81
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: frozen-dilemma
says: Hash-pinning the rule at genesis with no re-pin channel blocks
capture and reform with the same gate. The honest revision object and
the adversarial capture object are both REJECT — hash != pin. Whatever
keeps the adversary out keeps the fix out; the system's only response
to a wrong rule is to be wrong forever.
repo: scratch/poc-b66
commit: 77b4f81
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: adoption-cascade
says: Every adoption under Bmaj forces re-creation of every downstream
citation. Both the capture adoption (k=1) and the reform adoption
(k=3) returned cascade == 2 for two recorded verifications — the
visibility is mechanical, not rhetorical: change the rule, and the
count of objects that must be re-created is enumerable from the
ledger. This is the one thing objectification buys.
repo: scratch/poc-b66
commit: 77b4f81
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: reform-capture-symmetric
says: At every k, reform and capture pay the same price and produce
the same object shape. Bmaj(k=1) adopts capture with one signature;
Bmaj(k=3) adopts reform at exactly three and blocks it at two. The
verifier sees RuleObj(REVISION) and RuleObj(CAPTURE) as identical
machinery — the pin cannot tell a fix from a takeover. This is b65's
priced-identity tax one floor up: the mechanism prices the act, and
the act is the same for both sides.
repo: scratch/poc-b66
commit: 77b4f81
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: function-rule-grinding
says: The emergent rule (outcome = H(history||nonce)) does charge the
adversary real work: across 20 seeded trials the grind to land the
favorable hash window was nonzero every time with mean ~30 filings.
Scarcity of favorable outcomes is enforced by the function — this is
the only arm where the adversary's move has a measurable cost and no
author. But the same property makes honest reform indistinguishable
from adversarial filing: both are just adding history.
repo: scratch/poc-b66
commit: 77b4f81
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: collapse-to-rule-object
says: Arm C cannot express "the rule was wrong" — there is no rule to
revise. Changing the function means publishing a new function object,
and a published function that verification consumes IS a rule object.
Any amendment channel collapses C back into arm B, carrying the whole
frozen-or-amendable dilemma with it. The emergent rule escapes the
chooser by escaping adaptability.
repo: scratch/poc-b66
commit: 77b4f81
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: attribution-terminal
says: Composition across b64/b65/b66: the patch class for
"bind the chooser" contains exactly one member — attribution. b64:
labels bind, grievance repeats. b65: identities bind, the rule
repeats. b66: the rule binds as an object, and its changes become
countable cascade events while remaining unpreventable under any
channel that also permits reform. At every floor the machinery adds
the same single thing: who did it, written where everyone can check.
Chooserhood is never bound; it is only ever witnessed.
repo: scratch/poc-b66
commit: 77b4f81
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
