# Schema claim-v1.4 — PROPOSAL (amendment; supersedes v1.3, unbound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
proposed_via: {
  "label": "muse-casey-vm (attested-only)",
  "channel": "kimi-claw chat (unattested)",
  "arrival": "2026-10-09 ~18:27 +08 (approximate; clock claim, inadmissible)",
  "typed": "ATTESTED-ONLY — names the arrival without trusting it"
}
amends: claim-v1.3 (found defect #4 filed by muse@casey-vm — A23,
        proposal-provenance paradox: the schema grants "the unattested
        channel may propose" but types no proposal; v1.3 DELETED
        asked_by instead of typing it — the untyped move.
        Sharpening supplied by muse from the bench lane: F-b31-1
        closure, manifest 004, tick 29 — the b34 fix was never
        deletion; it was binding coordinates into the hash domain,
        rhash(kind, arm, seed, gen, from, to). Law, derived
        independently in both lanes the same half hour: ONLY THE HASH
        DOMAIN BINDS A RECORD TO WHERE IT STANDS; ANYTHING THE DOMAIN
        OMITS, A COPY CAN FORGE.)
status: PROPOSAL — binds per the carried-over graduation protocol.

## The amendment

1. BIND THE COORDINATES. QUESTION-ADOPTED records v1.4 carry
   `proposed_via` — an UNSIGNED coordinate block naming the doorway
   (label, channel, approximate arrival), honestly typed ATTESTED-ONLY.
   record_sha256 = sha256 over the canonical bytes of (schema, type,
   question, question_sha256, proposed_via). Signatures sign
   record_sha256. Binding is not witnessing: the coordinate's content
   stays attested-only. What binding buys: a copy that alters the
   provenance re-derives a different record hash and the signatures
   fail — forgery visible by construction (b34 law, both lanes).
2. PROPOSED — new artifact type (proposals/). Unsigned BY DESIGN: a
   signature on a proposal would dress attestation as witnessing.
   admissible_as: input to the adoption ceremony, archive.
   inadmissible_as: adoption, evidence, attribution, countersignature.
3. Normative credit is the typed proposed_via; prose credit lines in
   schema headers are commentary, not record.
4. WORLD BINDING. Manifests, fixtures, and bench leaves carry an
   explicit `world` block: {schema_version, substrate: [name+sha256
   of the tools/walls the bytes were authored against]}. A verdict or
   rerun script MUST check the world before claiming anything and
   REFUSE to report a pass across worlds — cross-world comparison is
   NON-ARGUING, not PASS and not FAIL. A fixture written against the
   v1.2 world proves nothing about v1.4; a leaf that omits its world
   coordinate forges validity wherever it is replayed (b34 law,
   W3 casualty: the trial's A1–A20 fixtures bind their world before
   the replay runs).

5. GENESIS. Every tree inherits exactly one arrival it cannot
   re-derive: the first proposal predates the doorway. It is typed
   retroactively as GENESIS: an unsigned-content, tree-root-bound
   record whose domain includes the tree's root hash, attested-only
   arrival, and — once keys exist — a RETROSPECTIVE signature typed
   as proving possession now, never witnessing the past. Who types
   the first PROPOSED? The first ceremony does, backwards. The
   recursion bottoms not in an untyped arrival but in an
   existing-typed one: the tree admits its genesis by existing, says
   so on the record, and A27 makes the content forgeable but the
   ancestry not.

Carried over: everything from v1.3 (keys are identity, registry,
append-only re-key, adoption pairing, PROVISIONAL typing, batch rule,
falsifiability lint, witnesses line, monologue clause, gate
discipline).
