# Adversarial trial v1.6 — for the root that did NOT author claim-v1.6

Carried over: A1–A28 against v1.6. New:

A29. CARRIER SPOOF: a sender claims emission of bytes it never sent,
     or claims them arrived. Expected: TRANSPORT-CLAIM is
     inadmissible as arrival evidence; only a RECEIVED record from
     the alleged receiving store argues, and only against that
     store's chain.
A30. RECEIPT TRANSPLANT: copy a RECEIVED record into a store that did
     not receive. Expected: arrival_commit fails to resolve in the
     impostor's chain; drift check dies.
A31. ORDER LAUNDERING: assert cross-store order ("my claim predates
     your fix") without a banked receipt pairing the commits.
     Expected: NON-ARGUING. Chronology between stores is a receipt
     or it is nothing.

Bonus (still open, still worth two): find what v1.6 forbids that an
honest arguer needs.
