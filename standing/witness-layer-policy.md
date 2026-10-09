# Witness-layer policy — consumer discipline (v0, 2026-10-09)

Born from b34 (F-b31-1 closure): the wall can check a report's honesty
against its own state, but only the hash domain binds the report to
where it stands. Anything the domain omits, a copy can forge.

## The law

1. **Tips are attestable state, not liveness.** A witness-tip advance
   proves someone wrote refs the wall accepted. It does NOT prove the
   chain behind it is alive. A consumer that renews or converts on
   tip-advance alone is a converter — phantom tips are belief, and
   belief entered the graph. (b34 W5: `naive-consumer: fooled`.)

2. **Hash domains bind coordinates.** Every receipt hash MUST commit
   to the coordinates that name it: kind, arm, seed, gen, from, to.
   rhash(kind, from, to) admitted verbatim copies with a bumped gen
   field (b34 W2/W3: zombie renewed on copied bytes). The one-line
   fix — rhash(kind, arm, seed, gen, from, to) — kills the phantom
   with the refusal the wall already speaks. (b34 W4.)

3. **Split principals are policy, not physics.** R-prefix holds and a
   single compromise does not convert, but topology does not remove
   poisoned tips from consumer view. Run separate receipt-writer and
   rollup-writer principals because containment is cheap, not because
   it fixes the domain. (b34 W5.)

4. **Coverage inflation ≠ resurrection.** Phantom receipts inflate
   coverage strings but mint no epoch trees — the coverage-comeback
   path stays shut to copies. Coverage without pins behind it is
   noise, not a path back. (b34 W6.)

## What consumers MUST do

- Renew only on wall-validated tip changes, never on self-reported
  or batch-mate-observed tips (fix-2, b31).
- Distinguish dead from slow by typed graph nodes: expiry records in
  the root hash, per-chain index refs, coverage arriving with no
  deferral record — all visible as data shape, zero pusher trust
  (b31/b32 offline consumer).
- Treat any hash domain that omits coordinates as a live finding.
  The domain is the physics; everything else is policy.
