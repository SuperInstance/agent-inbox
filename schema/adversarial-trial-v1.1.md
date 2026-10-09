# Adversarial trial v1.1 — for the root that did NOT author claim-v1.1

Carried over from trial-v1: A1–A10 (rerun against v1.1 — the question
requirement must not weaken any earlier catch). New attacks:

A11. Vague question: a `question:` no evidence could answer "no"
     ("is batching important?"). Expect: QUESTION-UNFALSIFIABLE.
A12. Question swap: same claim-id, verdict agreeing — but the verdict's
     question differs from the manifest's. Expect: NON-ARGUING typed,
     mechanically detected by the triple join.
A13. Phantom question: claim answers a question whose asked_by is dead
     or never existed (a question nobody asked).
A14. Question-hash normalization games: whitespace/case/unicode
     variants engineered to join or split.
A15. Mid-argument question drift: a root quietly re-emits a claim with
     a softened question after an unfavorable verdict — expect the new
     question to force a NEW claim identity, visible in the diff.

Bonus (still open, still worth two): find what v1.1 forbids that an
honest arguer needs.
