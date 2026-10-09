# Schema claim-v1.1 — PROPOSAL (amendment; supersedes claim-v1, which never bound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
amends: claim-v1 (found defect filed by muse@casey-vm via unattested
        channel, 2026-10-09 — the bonus question of adversarial-trial-v1)
status: PROPOSAL — binds only per the graduation protocol (carried over
        unchanged from v1): non-authoring root completes the trial,
        every attack caught, both roots emitted. Amendments thereafter
        need an adversarial pass by a root that did not author them.

## The amendment

1. `question:` REQUIRED on every claim — the question the claim answers,
   verbatim, falsifiable. Optional `asked_by:` — question authorship is
   provenance too (this architecture is question-driven; the asker is
   an author).
2. JOIN KEY becomes (schema-version, claim-id, question). Identical
   claim-ids with identical verdicts but different questions are
   NON-ARGUING — agreement without a shared question is the quietest
   monologue.
3. A claim that changes its question re-enters as a NEW claim
   (identity is the triple; the id is only a handle).

## The gift inside the field (falsifiability lint)

A `question:` no evidence could answer "no" is not a claim — it is
theater at the schema layer. Verdicts gain a typed result:
QUESTION-UNFALSIFIABLE. The lint finally has a *meaning* check, not
just a presence check: presence was L1, verifier-measured was L2,
question-shaped is the layer that asks what the claim is FOR.

## Meta (the schema eats its own cooking)

claim-v1.1 answers "what is a claim?" differently than claim-v1.
By its own rule it is therefore a NEW claim about claims, NON-ARGUING
against v1 artifacts. Artifacts banked under v1 (000, 001, 002) remain
valid as v1 claims with IMPLICIT questions; they join v1.1 arguments
only when re-emitted with explicit ones — as new claims.

Carried over unchanged from v1: manifest envelope, verdict record,
witnesses line, cross-schema monologue clause, gate discipline.
