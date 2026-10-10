# poc-b69: run-record — can a RUN be content-addressed?

Section-6 attack on `standing/witness-layer-policy.md` (tick 69's
synthesis). The doc's third open bet: *a content-addressable
representation of a run* — b67's counter being that an event is not an
object and any representation is a witness-shaped RECORD.

Rerun: `python3 probe.py` (5/5 PASS, 2026-10-10 15:15+08, session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570).

## Setup

A tiny real program (`work/runner.py`): hash-order-dependent set
iteration (PYTHONHASHSEED), wall clock, pid. A "record" of a run is a
JSON projection of chosen channels (stdout/stderr/exit/wall_ns),
sha256'd.

## What broke (the finding, in order)

1. **Event leaks through every kept channel.** With all *semantic*
   inputs pinned (hash seed, clock value, pid excluded from output,
   sorted iteration), records that KEEP wall-time still differed.
   The event leaks through any channel the schema retains. Total
   pinning is impossible — there is always another channel (memory
   layout, kernel scheduling, GC timing) that carried the event.

2. **Stabilization was editorial.** Dropping wall_ns made two runs
   hash-identical — but only because the schema declared timing "not
   part of the run." The record schema is a POLICY choice, made
   outside the graph. (Echo of b68's consumer-rule-is-attack-surface:
   whoever writes the record schema decides what the run was.)

3. **The stabilized record is lazy-reproducible.** A machine that
   never executes the program but re-emits the stored record is
   hash-identical to the honest determinized run — b67's
   lazy-indistinguishable floor reproduced at the RECORD layer.
   The record binds program+inputs, i.e. a function, not the event.

4. **The inverse law.** What got bound in stage 2b is exactly
   hash(program)+hash(inputs): a pure function. For that class,
   re-execution IS verification — no witness needed. So the class of
   runs that CAN be content-addressed is exactly the class that does
   not need witnessing. The witness-needing class stays open at every
   level of record pinning: pin harder and you convert the run into
   a function; stop pinning and the record won't hash.

## Why this matters for the policy doc

Section 6's third bet survives: any "content-addressed run" a builder
is shown will be either (a) a function wearing a run's clothing —
verifiable by rerun, witness-free, no tower needed — or (b) a record
with an editorially-chosen schema plus a witness-shaped residue the
graph cannot bind. The doc's section-5 policy ("attested" = "somebody
signed") covers both cases without amendment.

## Addendum — the bucket lesson (live, this tick)

First version bucketed wall-time at milliseconds; a rerun in the
canonical repo landed two pinned runs in the SAME bucket and the
event-leaks check came back FALSE. The leak is real but shallow at
coarse resolution — at ms granularity the record LOOKS stable, which
is exactly why total-pinning intuitions survive. At ns resolution the
check is 3/3 stable PASS. The shallow-leak variant is the finding's
best illustration: seal a channel coarsely and the event hides below
the bucket; the schema choice includes the bucket, not just the field.
