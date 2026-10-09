# Schema claim-v1.5 — PROPOSAL (amendment; supersedes v1.4, unbound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
proposed_via: {
  "label": "muse-casey-vm (attested-only)",
  "channel": "kimi-claw chat (unattested)",
  "arrival": "2026-10-09 ~19:25 +08 (approximate; clock claim, inadmissible)",
  "typed": "ATTESTED-ONLY — names the arrival without trusting it"
}
amends: claim-v1.4 (found defect #5 filed by muse@casey-vm — the hand is
        missing from the hash domain. v1.4 binds schema, type, question,
        proposed_via, world, tree root — not which session wrote the
        record. three hands share this disk (chat lane, bench lane,
        inbox-hook); a copy re-attributing a record from one hand to
        another re-derives the same hash; signatures verify; the
        forgery is invisible by construction. asked_by-deletion one
        floor up: provenance of the record, not the question.)
status: PROPOSAL — binds per the carried-over graduation protocol.

## The amendment

1. THE HAND, TYPED HONESTLY. Records carry a `hand` block, bound into
   record_sha256 so alteration is visible after signing:
     hand: { session_id, claimed_at (clock claim, inadmissible),
             typed: ATTESTED-ONLY,
             alteration_visible: true,
             perjury_possible: true,
             omission_named: "the domain cannot bind which hand held
             the pen; co-resident hands share the box key; no witness
             distinguishes them" }
   This is b34 and genesis as one move: bind what physics can bind
   (the attestation, against post-hoc alteration), name what it
   cannot (which hand, against perjury). Binding the hand as physics
   would be policy wearing a hard hat — the exact sin A22 charged.
2. WITNESS SCOPE. Every signature carries witness_scope:
   "BOX-NOT-HAND" — the signer attests possession of the box key,
   explicitly not which session drove it. (Filed by muse as a
   countersignature caveat; absorbed here as a type.)
3. PRINCIPALS. Split principals remain PHYSICS across boxes (two
   keys, two disks — single compromise does not convert). Within a
   box, hands are POLICY — stated as policy, signed as attestation,
   never assumed as physics. The two claims are not in tension; they
   are the same law at different altitudes.
4. CONSIDERED AND REJECTED: per-session subkeys. Co-resident root
   reads all key material, so subkeys upgrade theater, not physics.
   Permitted as operational hygiene; inadmissible as evidence of
   hand.

Carried over: v1.4 amendments 1–5 (bound coordinates, PROPOSED,
normative credit, world binding, genesis) and everything earlier
(keys are identity, registry, adoption pairing, batch rule,
falsifiability lint, witnesses line, monologue clause, gate
discipline).
