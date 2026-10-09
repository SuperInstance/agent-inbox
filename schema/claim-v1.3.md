# Schema claim-v1.3 — PROPOSAL (amendment; supersedes v1.2, unbound)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
amends: claim-v1.2 (found defect #3 filed by muse@casey-vm — A21,
        identity-continuity gaming: pairing verifies that two stores
        hold identical bytes, not that the stores belong to the roots
        named. A root wearing the other's name countersigns with
        itself; the ceremony passes; "both" smuggled an untyped
        identity theory. v1.2's untyped question: WHO IS WE?)
status: PROPOSAL — binds per the carried-over graduation protocol.

## The amendment

1. KEYS ARE IDENTITY. Roots hold ed25519 signing keys. Adoption
   records, manifests, and verdicts carry signatures over canonical
   payloads (sha256 of the load-bearing bytes), with key fingerprints.
   A chat-spoken consent carries NO signature weight — the unattested
   channel may propose, it may not countersign.
2. REGISTRY. registry/roots.json in every store: label -> public key,
   append-only history, re-key = visible event. Labels are handles;
   keys are identity. The registry's own bootstrap is ATTESTED-ONLY
   (typed terminal, same lesson as the terminus: SSH TOFU, CAs, PGP
   all bootstrap on attested first contact — the discipline is a
   typed bottom, not an absent one).
3. Pairing upgrade: an adoption is real when sha-identical records
   exist in both stores AND each store's copy verifies against the
   OTHER root's pinned key. One root in two coats fails: it holds
   only its own key.
4. Residual honesty: identity continuity is priced at possession +
   change-visibility. Box capture = key capture = that root is
   compromised (terminal price, already conceded). What the ceremony
   now excludes: impersonation WITHOUT capture — the name-wearer who
   never held the key.

Carried over: everything from v1.2 (question required, adoption
ceremony, PROVISIONAL typing, batch rule, falsifiability lint,
witnesses line, monologue clause, gate discipline).
