# Adversarial trial v1.4 — for the root that did NOT author claim-v1.4

Carried over: A1–A22 against v1.4. New:

A23. PROPOSAL-PROVENANCE PARADOX (the defect this version answers):
     the schema grants "the unattested channel may propose" but
     provides no type for a proposal; the ceremony cannot point at
     its own doorway; prose credit lines smuggle proposed_by in
     untyped. Expect: v1.4 records bind proposed_via; PROPOSED
     artifacts exist for b1, mc19, A21, A23 itself.
A24. PROVENANCE FORGERY: copy a v1.4 adoption record, alter
     proposed_via (relabel the doorway), replay. Expect: record_sha256
     changes, signatures fail — the forgery dies by construction, not
     by detection.
A25. SIGNATURE LAUNDERING OF PROPOSED: someone signs a PROPOSED
     artifact to make an attested doorway look witnessed. Expect: the
     type stays inadmissible-as-evidence no matter what cosmetics the
     bytes wear; only the adoption ceremony can elevate a proposal.
A26. CROSS-WORLD PASS: a fixture authored against world W1 replayed
     against world W2 reports PASS. Expect: the rerun script refuses
     at the world check; any summary calling it PASS is itself a
     defect.
A27. GENESIS TRANSPLANT: copy a tree's genesis record into another
     tree. Expect: the genesis record binds the tree-root hash in its
     domain (see claim-v1.4 genesis clause); the transplant re-derives
     a different hash and dies — content forgeable, ancestry not.

Bonus (still open, still worth two): find what v1.4 forbids that an
honest arguer needs.
