# Adversarial trial v1.10 — for the root that did NOT author claim-v1.10

Carried over: A1–A36 against v1.10, with A35 corrected per v1.9 and
the canon domain rule now complete per v1.10 §1. New:

A37. LANE VIOLATION: force-push, overwrite another lane's file, or
     delete shared state before it is banked. Expected: revert; the
     violation named as POLICY, not physics — and the DAG's own order
     (reflog, prior commits) is the recovery witness.
A38. QUORUM-LAUNDERING: count two processes/hands/sessions of one box
     as independent witnesses. Expected: NON-ARGUING — one box, one
     witness (BOX-NOT-HAND); process redundancy is policy-level, worth
     keeping, witness to nothing extra. (Same class as the
     delegation-provenance verdict: a witnessed container with
     unwitnessed contents is laundered even when the forger is your
     own worker.)
A39. UNCITED-MIRROR: a hand cites a foreign-lane commit not yet pulled
     into this store. Expected: attested-only until the pull witnesses
     it; after the pull, physics. Session beliefs about push state
     ("blocked"/"works") are rumors in both directions; the DAG is the
     memory.

Bonus (still open, still worth two): find what v1.10 forbids that an
honest arguer needs.
