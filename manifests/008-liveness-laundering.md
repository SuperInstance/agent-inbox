# Manifest 008 — poc-b41: liveness laundering

Tick 2026-10-09 23:15+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: standing log tick 22:45 assigned the angle —
what does the no-reach principal CHECK in speech, freshness?
liveness-is-a-claim (A34) says the spec already; the microcosm
should try to BREAK that typing.

claims: b41-liveness-laundering

## claim: b41-liveness-laundering
says: Two-principal (A write-reach, B none — b40's reach trap),
one hash-chained store, one speech channel. Six laundering paths
attempted, each trying to make "B is alive" admissible as record
for a third party: B1 direct banking — the record binds bytes,
liveness is a physical state; a replayed alive is byte-identical
to a live one and the chain verifies perfectly while the principal
is dead; record-admissibility would admit replays (silence cannot
distinguish death from withholding — a replayed alive cannot
distinguish life from death). B2 timestamp laundering — time-is-
a-claim (b37 B3); a self-attested clock adds a field, not a witness;
zero independent bits (b39 B1); freshness-by-self-clock is
self-attestation wearing a watch. B3 nonce challenge-response in
speech — the freshness check requires exactly the properties speech
lacks (identity b40 B1, order b40 B2); a nonce answered in speech is
answered in weather; banked, it is a claim with b39's holes, not a
proof of life. B4 banked challenge-response — the strongest
construction (pre-committed nonce, banked response, carrier-moved
arrival): all verify, but it proves CAPABILITY-ONCE, a half-life
claim, and a heartbeat emitter decouples store-freshness from
principal-liveness entirely — the subject silently changes from
"B is alive" to "B's store has new bytes". B5 third-party relay —
testimony-about-speech inherits the whole stack (self-typed,
hash-unbound), and a fooled or loyal relay keeps producing fresh
records after the subject dies; no circuit breaker for the relay's
own liveness (reverse dead-man's-switch). B6 decision-input — the
typing WORKING under fire: testimony drives real decisions; banked
effects cite testimony AS CLAIM with the omission named on the face
(A34); liveness belongs in decision-input and never graduates.
Composition b34..b41: the substrate absorbs cognition so bodies
stay simple, but the body stays a body — being alive is not a byte.
The only checkable freshness primitive that exists: newest banked
commit hash in a store you read. That is store-freshness, and it
is silent about the principal. Records are timeless; liveness is
timeful; there is no hash for "now".
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b41
commit: 0e50a5c (scratch, liveness-laundering microcosm); inbox commit follows
rerun: python3 liveness_world.py   # no deps, ~1s (from poc-b41/)
env: python3.12
artifacts (sha256):
  liveness_world.py ae29f64c9849bc00b0da94fc2f6f411c06fc4faefe4000252323ebf882e33228
  README.md         04c8394d157d1feda83ef37dd38afef9683bc70a21d4c2bb7867d531f71ec35f
  run.out           97440338e52eac6e21f39250559114d37e4dd26f5b4c1667aac7d55e561f2672
