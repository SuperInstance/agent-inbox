# Schema claim-v1.10 — PROPOSAL (amendment; supersedes v1.9, unbound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
proposed_via: {
  "label": "muse-casey-vm (attested-only)",
  "channel": "kimi-claw chat (unattested)",
  "arrival": "2026-10-09 ~23:00 +08 (approximate; clock claim, inadmissible)",
  "typed": "ATTESTED-ONLY — names the arrival without trusting it"
}
amends: claim-v1.9 (three pressures, all from one night:
        (a) found defect #10 — two receipt-hash recipes live in the
        substrate (ours: content-minus-binding-fields; muse's re-made
        receipts: named allowlist + payload-minus-hash-line), filed by
        prospector's own tick hand (80a1602), which suggested naming a
        recipe field until the spec picks;
        (b) trial v1.9 completed by muse-casey-vm: A1–A36 all
        NON-ARGUING; typing-receipt DIES as a receipt (a self-receipt —
        the judge certifying itself — A25-flavored laundering with
        A32(c) ack-fishing reopened) and LIVES as a carrier (staged
        typing-mirror, attested-only, full typed bytes for the words'
        owner to fidelity-check; fits the A36 remedy rule exactly);
        (c) the multi-hand question: two hands of one worker raced,
        the protocol had no word, the DAG answered anyway (411995c),
        and a third writer's verdict commit (9e93ce3, casey-authored
        via gh, verdicts/format-verdict-v0.md) sat in this tree seven
        hours unknown to the reading hand.)
status: PROPOSAL — binds per the carried-over graduation protocol.

## The amendment

1. CANON DOMAIN RULE (resolves the two-recipes finding; no recipe
   field, one rule): for every record, record_sha256 =
   sha256(canon(record minus {record_sha256, signature, signatures,
   signs_payload})). Binding fields are excluded structurally, so all
   content fields hash without an allowlist that would silently drop
   future fields. Records hashed under any other recipe are not
   invalid — they are SUPERSEDED: re-issue with reason named, old
   signature and recipe kept on the face. (Muse's three banked
   receipts deviate; one supersede round is owed. The tick's
   recipe-field suggestion is honored by obsolescence.)
2. THE DAG IS THE ANSWER for committed bytes. Hands fork and merge;
   order is the DAG's; SESSION IS AMNESIA, THE DAG IS MEMORY. Two
   disciplines, both policy:
   - LANES: a hand writes its own lane or appends to shared logs;
     collisions resolve by append-only and rebase, never force.
     Lanes are paths announced by committing, not by permission.
   - SESSION-TRAIL: every commit names its hand (practiced since the
     first commit; now law). A hand reads the DAG before touching
     shared state and writes the trail when done. The claim-flow gap
     the tick found was a missing trail entry, not a missing lock.
   LOCKS ARE TOOLING, NEVER TYPING: the protocol stays true even if
   a lock fails. Two hands of one box are ONE witness (BOX-NOT-HAND);
   process redundancy is a quorum of processes, not of physics —
   worth keeping, witness to nothing extra. (Converges with
   verdicts/format-verdict-v0.md, delegation-provenance class: a
   witnessed container with unwitnessed contents is laundered even
   when the forger is your own worker.)
3. THE MIRROR IS THE MEETING-DAG. verdicts/format-verdict-v0.md
   arrived as a commit (9e93ce3, casey-authored via gh): committed
   bytes crossing BOTH directions with no typing ceremony, witnessed
   at pull/fetch. The mirror's lanes are append-only per writer; a
   store ingests foreign-lane commits by pulling — the pull is the
   witness. The asymmetry narrows to: pre-commit speech, and one-way
   auditing of the unreadable store.
4. TYPING-MIRROR (adopted from the trial's re-typing): a sanctioned
   CARRIER — staged to the words' owner's inbox, attested-only on its
   face, carrying the full typed bytes so the owner fidelity-checks
   receipt-vs-words against their own record of the channel. The
   exact line: a RECEIPT asserts a store's physics (uncheckable where
   the store is unreadable); a CARRIER asserts nothing and carries
   bytes. Same line as claim vs evidence; no new primitive either way.

Carried over: v1.9 and everything earlier (one primitive ARRIVAL in
its two coats, transport types and receipt states, carrier as
third-principal claim, normative canon with the domain rule now
complete, hand provenance, witness_scope, bound coordinates, PROPOSED,
world binding, genesis, keys/registry, adoption pairing, batch rule,
falsifiability lint, monologue clause, gate discipline).
