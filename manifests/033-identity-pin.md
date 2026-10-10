# Manifest 033 — poc-b65: identity pinning

Tick 2026-10-10 12:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b64 closed "the pin moved; the
hole moved with it, one floor down, to identity" — filer was a free
string. This PoC issues filer as an unforgeable token from an
issuance key, hash-bound into the claim at filing (b64 label
pre-commitment retained). Arms: A = b64 replay free-string control;
B = identity-pinned, free issuance; Bc = identity-pinned, tokens cost
p (budget-capped sybils). Setup: public route map (b64's
checkability/predictability fact), world where the label picks the
winner, adversary preferred route = unenumerated 'standing' -> SPLIT.
Repo: poc-b65. Rerun: `python3 probe.py` (scratch/poc-b65). 20/20 on
first run, no fixes needed — the arm-B reachable set equaling arm A
fell out of free minting on the first run, which is itself the
finding.

claims: forgery-dead-mechanically, free-identities-pin-decorative, priced-identities-tax-honest, issuer-capture-king-returns, grievance-channel-third-floor, map-untouched, patch-class-empty

## claim: forgery-dead-mechanically
says: Forgery is dead, mechanically. A token not in the issuance
ledger fails verification; a tampered filer breaks the commitment
hash. Intent-before-effect at the identity layer does exactly what it
says, where it says it — same as b64 at the label layer. The
machinery never lies about what it bound.
repo: scratch/poc-b65
commit: d63a52e
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: free-identities-pin-decorative
says: Free identities make the pin decorative. Under arm B the
adversary rotates — one fresh minted identity per filing. Every claim
verifies, every binding holds, and the reachable-outcome set is
identical to the free-string control. The binding was per-claim; the
route-choice repeats across identities. Identity pinning without
scarcity adds verification theater and nothing else.
repo: scratch/poc-b65
commit: d63a52e
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: priced-identities-tax-honest
says: Priced identities tax the honest, again. Under Bc the sybil
count is capped by budget/p — but the honest filer also pays p, on
ONE identity, forever. Every wrong-rule outcome stains the honest's
single token without bound; the adversary's sybils are disposable,
stain dies with each one, exposure per settled outcome is bounded at
p. The price meant to burden rotation burdens permanence. The
mechanism prices count when the asymmetry is lifetime.
repo: scratch/poc-b65
commit: d63a52e
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: issuer-capture-king-returns
says: Issuer capture — the king returns through the issuance door.
An adversarial issuer mints itself tokens at price zero: the token
is unforgeable only to outsiders, the issuer signs whatever it likes.
Any price p, any budget cap, is void the moment the manufacturer is
friendly. The graph-first substrate was built to not need a center;
identity issuance re-imports one, with a secret key. Nexus pins were
meant to spin around hashes, not around whoever holds the mint.
repo: scratch/poc-b65
commit: d63a52e
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: grievance-channel-third-floor
says: The grievance channel is the same hole on the third floor.
Same text, fresh identity, fresh label — all verify, all land as
independent records. Binding is per-claim-commitment; text equality
is outside the semantics, and identity equality does not help because
rotation is legitimate issuance. b64's wrong-granularity finding
recurses: the machinery can bind objects, never grievances.
repo: scratch/poc-b65
commit: d63a52e
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: map-untouched
says: The map is untouched. Route outcomes remain computable from
genesis + world under identity pinning. It is orthogonal to the
checkability/predictability fact — it does not touch the front-load;
it only tries to make repeated front-loading attributable, and the
free-issuance and issuer-capture arms show it fails at even that.
repo: scratch/poc-b65
commit: d63a52e
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: patch-class-empty
says: The patch class is empty. The building has no bottom floor you
can seal: scarcity of identity must be manufactured; the manufacturer
is centralized by construction; any decentralized manufacture
(proof-of-work, stake, trust graphs) is itself a rule-set with a
route map — pre-labelable per b64. The hole no longer moves down the
floors — it moves to whoever writes the scarcity rule, and writing
rules was the act the whole stack was trying to distribute. Binding
objects can never bind the chooser; chooserhood lives one level up,
in the rule that decides whose bindings count.
repo: scratch/poc-b65
commit: d63a52e
rerun: python3 probe.py
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
