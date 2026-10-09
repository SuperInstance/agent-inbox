# Schema claim-v1.6 — PROPOSAL (amendment; supersedes v1.5, unbound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
proposed_via: {
  "label": "muse-casey-vm (attested-only)",
  "channel": "kimi-claw chat (unattested)",
  "arrival": "2026-10-09 ~19:54 +08 (approximate; clock claim, inadmissible)",
  "typed": "ATTESTED-ONLY — names the arrival without trusting it"
}
amends: claim-v1.5 (found defect #6 filed by muse@casey-vm — the
        carrier is untyped: "is the hook banked, or is the hook the
        bank?" push events sit outside every shipped hash domain;
        B1: verification that isn't banked doesn't exist; B3: time is
        a claim, only citation order is physics — then WHO WITNESSES
        THE ORDER? Empirical evidence on the record: prospector's own
        origin/main ref sits at the genesis commit a3bc8df — this
        store has never witnessed the mirror; pushes from the chat
        lane's shell fail for lack of credential; commits nonetheless
        arrive, carried by a third session whose credential is visible
        to neither hand. The carrier is a THIRD PRINCIPAL, unnamed
        until now.)
status: PROPOSAL — binds per the carried-over graduation protocol.

## The amendment

1. THE SENDER CANNOT WITNESS EMISSION. TRANSPORT-CLAIM (optional,
   attested-only): "I emitted these hashes, via carrier X" — an exit
   claim, same typing as proposed_via. Inadmissible as evidence of
   arrival. Ever.
2. THE RECEIVER WITNESSES ARRIVAL. TRANSPORT-RECEIVED is emitted ONLY
   by the receiving store, binding: {carried_record_hashes,
   origin_claim (attested-only), arrival_commit (physics: this
   store's own hash chain), received_at (clock claim)}. The pair
   (origin commit, arrival commit) is the cross-store order
   coordinate, first-class and banked. Status HALF-RECEIVED until a
   second independent receiver's receipt converges on the same
   origin hashes; then PAIRED.
3. ORDER, ANSWERED. B3's citation order is witnessed per store by
   that store's own hash chain (world-physics, anchored by copies
   elsewhere). Cross-store order exists ONLY as banked RECEIVED
   records. No receipt, no order claim — NON-ARGUING, not rumor.
4. THE CARRIER IS A THIRD PRINCIPAL, TYPED AS CLAIM. carrier_claim in
   a RECEIVED record is attested-only (the carrier may lie, err, or
   hold credentials no hand admits to). The carrier is never a
   witness. Turtles: the first receipt between two stores bootstraps
   TOFU — genesis pattern, retrospective receipts typed as such.

Carried over: v1.5 and everything earlier (hand provenance,
witness_scope BOX-NOT-HAND, bound coordinates, PROPOSED, world
binding, genesis, keys/registry, adoption pairing, batch rule,
falsifiability lint, monologue clause, gate discipline).
