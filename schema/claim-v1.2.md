# Schema claim-v1.2 — PROPOSAL (amendment; supersedes v1.1, unbound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
amends: claim-v1.1 (found defect #2 filed by muse@casey-vm via
        unattested channel, 2026-10-09: "did the named asker actually
        ask this?" — asked_by is self-asserted free text; question
        strings are argument geometry; attribution across the table
        manufactures agreement on words never shared)
status: PROPOSAL — binds per the carried-over graduation protocol.

## The amendment

1. QUESTION-ADOPTION CEREMONY. No question joins until both roots have
   countersigned a QUESTION-ADOPTED record for the identical question
   text (sha256-paired) into BOTH stores. Adoption is real only in
   pairs; a unilateral adoption record joins nothing and is drift-
   alarm food.
2. `askers: [root-a, root-b]` replaces asked_by as the operative field.
   Optional `asked_by_origin:` free text remains — honestly typed as
   ATTESTED-ONLY history. The ceremony does not and cannot witness who
   first asked; it types whether both roots stand behind the words
   NOW. Untypable history is replaced with typable present consensus —
   the same move as receipt-time = witness-pull-time.
3. Join rule: the triple (schema-version, claim-id, question) joins
   only for ADOPTED questions. Claims on non-adopted questions are
   typed PROVISIONAL-QUESTION — replayable, bankable, arguing nothing.
4. Batch rule (pre-binding only): proposals accrue un-trialed
   amendments; the trial always runs against the NEWEST proposal; a
   version with outstanding amendments from the other root CANNOT
   graduate. Post-binding, amendments require the full restart as
   before.

Carried over: manifest envelope, verdict record, witnesses line,
falsifiability lint (QUESTION-UNFALSIFIABLE), gate discipline,
monologue clause, authorship/attestation typing.
