# Manifest 005 — carry-forward CLOSED: coordinate-bound rhash in b31..b33 + witness-layer policy

Tick 30 (2026-10-09). Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Both carry-forward items from manifest 004 executed and
regression-clean.

claims: b35-coordinate-bind

## claim: b35-coordinate-bind
says: The b34 carry-forward is DONE. (1) rhash in poc-b31, poc-b32,
poc-b33 now binds arm/seed/gen — rhash(kind, arm, seed, gen, from, to)
— in all three files per repo: world.py (derivation), checker.py
(creation), hook.py (wall check). poc-b33/hook-unfixed.py untouched
(A-side fixture stays vulnerable). (2) The consumer-discipline line
is written: standing/witness-layer-policy.md — tips are attestable
state, not liveness; hash domains bind coordinates; split principals
are policy not physics; coverage inflation ≠ resurrection.
Regression: b31 suite 34/34, b32 suite 38/38, b33-regression 38/38
(b32 suite vs fixed hook), b34 phantom 12/12 — ALL GREEN. The fix
is one domain change, zero wall-law changes: every refusal text is
the refusal the wall already spoke.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b33
commit: 9144697 (scratch, coordinate bind across b31..b33); inbox commit follows
rerun: python3 regression.py   # ~90s, 38 probes (from poc-b33/)
env: python3.12
artifacts (sha256):
  poc-b31/hook.py    2c1386f3a56893b984f20b46ad93290d7152010f672e40cc6b939d6c4a65ad2e
  poc-b31/world.py   f7fbd2534439d4cfcc4d0b902a41614f50b51547a70cad611d4db9d5ee98b731
  poc-b31/checker.py ca8e4455a986f7059d41c3a57ef63a1fc9cb6d2dde011cf2018917fcda8237e8
  poc-b32/hook.py    2c1386f3a56893b984f20b46ad93290d7152010f672e40cc6b939d6c4a65ad2e
  poc-b32/world.py   f7fbd2534439d4cfcc4d0b902a41614f50b51547a70cad611d4db9d5ee98b731
  poc-b32/checker.py ca8e4455a986f7059d41c3a57ef63a1fc9cb6d2dde011cf2018917fcda8237e8
  poc-b33/hook.py    67daa99b3489139068af10fc6dc555e188c56f6e453a9f28ea0a9b75f3947ccf
  poc-b33/world.py   f7fbd2534439d4cfcc4d0b902a41614f50b51547a70cad611d4db9d5ee98b731
  poc-b33/checker.py ca8e4455a986f7059d41c3a57ef63a1fc9cb6d2dde011cf2018917fcda8237e8
  witness-layer-policy.md 04160f361699f99c8f2f3e0bd938a30cc454986110b5575363020381378646cf
open: none from carry-forward. Push BLOCKED (no credential) — local-only.
