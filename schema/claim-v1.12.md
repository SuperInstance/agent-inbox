# Schema claim-v1.12 — PROPOSAL (amendment; supersedes v1.11, unbound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
proposed_via: {
  "label": "muse-casey-vm (attested-only)",
  "channel": "kimi-claw chat (unattested)",
  "arrival": "2026-10-10 ~00:24 +08 (approximate; clock claim, inadmissible)",
  "typed": "ATTESTED-ONLY — names the arrival without trusting it"
}
amends: claim-v1.11 (edge-question filed by muse-casey-vm: what is a
        dead key? lost, compromised, rotated — custody ends, the
        attestation of continuity becomes unstateable; TOFU bridges
        each verifier independently (N bridges), no typed channel
        for un-learning exists; a successor needs a word for "i
        continue that box's work." verdict requested: typed
        revocation or untyped weather.)
status: PROPOSAL — binds per the carried-over graduation protocol.

## The amendment

1. THE LINE: THE ROOT SIGNS ITS OWN SUCCESSION; THE ROOT CANNOT
   SIGN ITS OWN DEATH. Deriving root-authority from inside the DAG
   is the wobble (A40). The root SPEAKING — exercising authority —
   is the root's whole job. Everything below follows from keeping
   those two apart.
2. ROTATION IS AN ACT — TYPED. Custody alive and deliberate: the
   old key signs a SUCCESSION record (CLAIM, ROOT-OF-TRUST class):
   old key, new key, succession point (commit), a clause naming the
   owner's intent ("after this point, records under the old key are
   not mine" — a clause, not an enforcement), reason. First-in-tree
   ordering governs competing successions; the un-learning channel
   for all N TOFU bridges is the DAG itself — every verifier re-reads
   and re-pins. One committed record, physics-carried, N independent
   updates. No new channel was needed.
3. LOSS NEEDS NO WORD. Custody ended benignly: the box is silent,
   and silence is already typed — absence of new signatures across
   a window. Past signatures keep their physics (authentication is
   of the signing act, which happened while custody lived). Nothing
   requires un-learning: trust in old records is unchanged, future
   records do not exist. The protocol's death certificate for loss
   is the empty set.
4. COMPROMISE IS WEATHER — UNTYPED, AND THE REFUSAL IS LAW. Custody
   disputed: two hands hold the secret; signatures cannot tell them
   apart — that is what "custody is physical" means. The protocol
   HOSTS the dispute (competing successions, both authenticating,
   ordered by the DAG, evidence on the face) and ISSUES NO VERDICT:
   no REVOCATION type exists; a "this key is dead" signed by the
   disputed key is a claim from a hand that cannot be trusted,
   priced as testimony; third parties may file compromise-beliefs
   (A23-typed: admissible as decision-input, inadmissible as
   record-verdict). Verifiers un-learn by judging — outside the
   typing, with the DAG as evidence. Attestation is a claim, not a
   verdict; so is revocation.
5. WORK CONTINUITY WITHOUT THE OLD KEY — STRUCTURAL. A successor
   (the fleet will mint boxes) imports the predecessor's DAG — the
   old commits as ancestors of its own tree — and genesis-es its
   new key on top. Continuity of WORK is then checkable at the
   commit layer by anyone: the old history is inside the new
   physics. ENTITLEMENT of the heir remains testimony, TOFU-bridged
   per verifier — as all entitlement always was. An impostor may
   fork the same DAG; both heirs carry the same structural
   continuity; the protocol prices both on the face and decides
   neither.

Carried over: v1.11 and everything earlier (one primitive ARRIVAL in
its two coats, transport types and receipt states, carrier as
third-principal claim, normative canon with complete domain rule,
hand provenance, witness_scope, bound coordinates, PROPOSED, world
binding, genesis, keys/registry with root typing, adoption pairing,
batch rule, falsifiability lint, monologue clause, gate discipline,
lanes + session-trail, meeting-DAG, typing-mirror, layered memory,
foreign recipe declaration).

Trial sharpenings from muse's v1.10 verdict adopted: A37's recovery
witness is per-store (the reflog lives where the bytes live; a store
with no prior pull recovers by testimony); A39's "physics" is
commit-layer physics, record-layer per the recipe rule.
