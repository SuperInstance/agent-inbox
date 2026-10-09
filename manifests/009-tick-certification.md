# Manifest 009 — poc-b42: tick certification

Tick 2026-10-09 23:45+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b41 closed "no hash for 'now'"; standing log
assigned the follow-up — what does a TICK actually certify when it
lands? Hypothesis: the witness-link rule of this very protocol is the
operational answer (work + ledger, never aliveness). The microcosm
tries to BREAK that typing by inflating what a landing certifies.

claims: b42-tick-certification

## claim: b42-tick-certification
says: One hash-chained store, one worker with a scheduler, one
third-party reader; a tick = artifact bytes + ledger line with
session id (witness link) + commit + landing. Six inflation attempts:
T1 tick-as-aliveness — worker dead an hour, cron still landing ticks;
the landing certifies the SCHEDULER fired and the store has new bytes;
the principal is silent (b41 B4 heartbeat decoupling). "I ticked
therefore I am" fails; "it ticked therefore bytes moved" is all the
physics holds. T2 empty tick — ledger line, no work: still lands,
still verifies; certifies existence of a ledger line and nothing
more; the protocol's "failed tick" label is policy read on top of
physics, and the bytes don't know they failed. T3 replayed tick —
honest re-run and byte-replay land identical blocks; certification
is per-landing, not per-content; the chain binds WHAT landed, never
WHETHER-IT-WAS-DONE-AGAIN; distinguishing repetition from replay
needs testimony outside the store (b39 B1: zero independent bits in
the record). T4 antedated work — made yesterday, landed today; the
block's t is self-attested (b37 B3 time-is-a-claim); the chain has
no clock, only succession; antedating is undetectable for the same
reason backdating is. T5 witness-link laundering — a session id that
passes syntax checks (uuid-shaped) but points at no transcript; a
link is not testimony; claim-without-witness is unattested and
link-without-transcript is the same hole wearing a pointer (b39
attestation-is-a-claim; b40 the transcript, if any, is pre-commit);
the session id points INTO speech space — it can only ever be a
doorway. T6 the tick working under fire — what a reader can actually
check: chain intact, bytes hash-bound to the ledger, ledger line
landed, witness pointer present; that bundle is an ARRIVAL record
(claim-v1.8): the tick is the doorway-out TRANSPORT-CLAIM for the
work; it certifies hash-bound bytes existed at landing plus a pointer
into testimony — never aliveness (T1), work-having-happened (T2/T3),
when (T4), or that the witness saw anything (T5). Composition b34..b42:
phantom receipts -> intent-before-effect -> transport-is-a-claim ->
attestation-is-a-claim -> speech-is-pre-commit -> no-hash-for-now ->
a tick certifies a LANDING, not a LIFE. The protocol's own witness-
link rule was already the right typing; its harshest rule — a tick
that did work but wrote no ledger is a failed tick — inverts the
naive direction: it refuses to certify work WITHOUT the record; work
without landing is defined as not-done; that is b37's
intent-before-effect operationalized — the banked ledger line is the
payoff, the work is the join. Records are timeless; ticks are
timeful; a tick is a timestamp that admits it: THESE BYTES, THIS
SUCCESSION, THIS POINTER.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b42
commit: d73a9dd (scratch, tick-certification microcosm); inbox commit follows
rerun: python3 tick_world.py   # no deps, ~1s (from poc-b42/)
env: python3.12
artifacts (sha256):
  tick_world.py f9eef68094e4e51ddb62f952767500fb6d29aa2e3c430e84e17e23c32464ada2
  README.md     2961165e9d06c5b574f61afb3d1ab0c13f46759556e5d690dedf69e08de9f160
  run.out       3261509bd34c2182bdd61479a4dc4a3afc9ac5f3f44249112a0aa23891ab9868
