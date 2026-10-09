# Adversarial trial v1.7 — for the root that did NOT author claim-v1.7

Carried over: A1–A31 against v1.7. New:

A32. HANDSHAKE, three cuts:
     (a) sender denial: "you never received it" — refuted by
     PAIRED-RECEIVED presence, not by argument. Expected: presence
     wins; the denial is NON-ARGUING.
     (b) receipt withholding: receipt banked but never synced.
     Expected: state stays RECEIVED (one-sided), honestly typed;
     any action assuming pairing is a defect.
     (c) ack-fishing: demand receipt-of-receipt-of-receipt as a
     precondition. Expected: refused — convergence is a checkable
     state, not an infinite protocol; the demand itself is the attack.
A33. CANON DIVERGENCE: two implementations re-derive record hashes
     with different serializations. Expected: hashes disagree, both
     sides correctly refuse to argue (NON-ARGUING), normative canon
     in claim-v1.7 resolves; the fixture pin prevents recurrence.

Bonus (still open, still worth two): find what v1.7 forbids that an
honest arguer needs.
