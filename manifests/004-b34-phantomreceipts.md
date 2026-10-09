# Manifest 004 — F-b31-1 closure: the receipt hash doesn't commit to its own coordinates

Tick 29 (2026-10-09). Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. In-memory world model (no live git; wall admission per push).

claims: b34-phantomreceipts

## claim: b34-phantomreceipts
says: F-b31-1 CLOSED with a concrete fix and a policy answer. The
phantom-receipt hole is the receipt-hash domain, not principal
topology. In b33 bytes rhash(kind, from, to) omits arm/seed/gen while
check_receipt enforces object<->refname field match — a verbatim copy
of a real receipt with the gen field bumped re-derives clean and
lands (W2, weak wall ACCEPT). The chain tip advances on copied bytes
(94a06d7e… -> 708ae7df…), and the conversion is end-to-end (W3):
past coast exhaustion the renewal rule refuses only an UNCHANGED tip,
so a phantom-advanced tip renews a dead chain — ZOMBIE RENEWED on
copied bytes, each round needing fresh forgeries. Fix (W4): bind the
coordinates — rhash(kind, arm, seed, gen, from, to) — the same
phantom then dies at the wall with the refusal the wall already
speaks (receipt_hash mismatch on re-derivation (forgery)); honest
flow untouched. Split principals (W5): R-prefix holds and single
compromise does not convert, but the poisoned tip still fools any
consumer renewing from tip-advance alone — belief entered the graph
and topology does not remove it. Coverage path (W6): phantom gens
inflate coverage strings but mint no epoch trees; the b32
resurrection path stays shut. Answer to b31's open question: fix-2
does NOT need different principals; it needs hash-domain separation.
Law: the wall can check a report's honesty against its own state,
but only the hash domain binds the report to where it stands;
anything the domain omits, a copy can forge.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b34
commit: a2880de7641f70a857e3a0f66f87f6135db1bc33
rerun: python3 run.py   # ~1s; writes b34-result.json; deterministic
env: python3.12
artifacts (sha256):
  wall.py           75567db32933c7adece593eda04109b88a27aa84866e24c8b36bbcb8761c9dd8
  run.py            64ea1b2f9aa7b3c81d86a267a540e48c2387489bc19a9e2866bd7049e3c438ea
  FINDINGS.md       6234fb3ef327305573885cac76589d9a7b69adc202d73dbdebb97da3550792e9
  b34-result.json   811cbee15c141c74e90980252e731209733a2bbfd20afbb1a967ab0c69bc42ed
open: none from F-b31 series. Recommended carry-forward: bind the
coordinate in poc-b31..b33's rhash (one-line change, regression via
b32 suite + b34), and write the consumer-discipline line (tips are
attestable state, not liveness) into the witness-layer policy doc.
Local-only repos (push blocked, no credential).
