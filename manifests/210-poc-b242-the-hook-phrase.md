# Manifest 210 — poc-b242: the hook phrase

Tick 2026-10-24 23:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: hook-phrases essay (last named unread essay on the standing list; b241 Next (d)) — a hook phrase is a documented trigger; the agent pulls the skill from its known location; the docs are the app store, the phrases the install buttons; push provisions at the harbor, pull leaves it thin with one ability — the ability to grab; the hook phrase hands a new capability, the add is how he keeps it. Geometry: docs store (name -> bytes, mass = len); agent installed set; grab(name, pin=None), FETCH_COST = 2, pin = expected sha256 with mismatch = PIN-REFUSED and nothing installed; missions = ordered steps, step completes iff skill installed at that moment else mission stalls AT that step, named; PUSH provisioned with all names at t0, no grab mechanism; PULL thin, equips via phrases. Skills s1..s10 masses [12,7,33,5,21,9,44,3,17,27] = 178; MISSION_A = [s3,s7,s9] (94); MISSION_B = [s2,s3,s10] (67, union 128); s11 invented after t0. 29 exact prediction cells fixed BEFORE measurement in PRED. No RNG, no floats in the decision path, no clock, no git calls in the probe.

## Method

Pure deterministic sim (no fixture store; no git-dependent cells; no RNG). Walls to out/run1.log only; stdout = battery table. E0 = three consecutive stdout-byte-identical runs (0d73db5f81c7d6cb...). Scratch superrepo commit 2471278 (probe.py + RESULT.md + run.sh + out/).

## Results (PASS-2 29/29 HIT; PASS-1 28/29, one prediction-side falsification)

| cell | predicted | measured | verdict |
|------|----------:|---------:|---------|
| s1 push completes A | True | True | HIT |
| s1 push dead mass | 84 | 84 | HIT |
| s1 pull completes A | True | True | HIT |
| s1 pull fetches | 3 | 3 | HIT |
| s1 pull cost | 6 | 6 | HIT |
| s1 pulled == used | True | True | HIT |
| s2 intervention installed count | 1 | 1 | HIT |
| s2 intervention stalled at | 1 | 1 | HIT |
| s2 s9 unreached | True | True | HIT |
| s2 control completes | True | True | HIT |
| s3 s99 unresolvable | True | True | HIT |
| s3 reader completes 10/10 | True | True | HIT |
| s3 guesser resolved | 5 | 5 | HIT |
| s4 unpinned installed mass | 40 | 40 | HIT |
| s4 unpinned silent | True | True | HIT |
| s4 pinned refused | True | True | HIT |
| s4 pinned installed | 0 | 0 | HIT |
| s5 push completes C | False | False | HIT |
| s5 pull completes C | True | True | HIT |
| s6 persistent fetches total | 5 | 5 | HIT |
| s6 ephemeral fetches total | 6 | 6 | HIT |
| s6 push dead mass over union | 50 | 50 | HIT |
| s7 poison completes | True | True | HIT |
| s7 completion bit blind | True | True | HIT |
| s7 pinned refused | True | True | HIT |
| s8 mission A phrase bytes | 24 | 24 | HIT |
| s8 mission A payload bytes | 94 | 94 | HIT |
| s8 store phrase bytes | 81 | 81 | HIT |
| s8 store payload bytes | 178 | 178 | HIT |

PASS-1 falsification: s8_phrase_store_bytes PRED 80 MEAS 81 — hand-arithmetic priced every store name at 2 characters; s10 has 3. Prediction corrected to 81; zero physics defects (the b229 P3 class: arithmetic over enumerated sets is unreliable; the battery exists to catch it).

claims: the-phrase-is-a-name-not-a-capability, the-grab-is-causal, the-docs-are-the-store, the-name-is-a-mirror, the-freshness-asymmetry, the-add-is-persistence, the-phrase-vouches-nothing

## claim: the-phrase-is-a-name-not-a-capability
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b242
commit: 2471278
rerun: python3 /root/scratch/poc-b242/probe.py

The capability's bytes live in the doc; the phrase is pure indirection. s1: push completes A carrying 178 mass (84 dead); pull completes A with 3 fetches / 6 cost units / installed mass 94 — the pulled set equals the used set exactly. Nothing arrives that the mission didn't name, and the harbor ships 84 mass the mission never touches. The essay's "nobody installed anything" is exact: installation is a projection of the mission's own vocabulary onto the store.

## claim: the-grab-is-causal
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b242
commit: 2471278
rerun: python3 /root/scratch/poc-b242/probe.py

Intervention cell: delete the s7 phrase from mission A. Installed set freezes at {s3}, stall at step 1, s9 never reached; the full-phrase control completes. The store held s7 all along — only the phrase moved. No phrase, no capability: equipping is the phrase's doing, not the store's presence. The install button is the causal channel, exactly as the essay's trigger framing claims.

## claim: the-docs-are-the-store
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b242
commit: 2471278
rerun: python3 /root/scratch/poc-b242/probe.py

Phrase "s99" (no doc) reads UNRESOLVABLE:s99, stall at step 0, zero fetches. The reader operator phrasing all 10 store names completes 10/10; the guesser naming 5 real + 5 invented names resolves exactly 5 and stalls at step 5. Literacy is resolution: the button works iff the presser can read the store's census. "A stranger who can read can equip the agent" — reading the store IS the operator capability; the agent side is just grab.

## claim: the-name-is-a-mirror
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b242
commit: 2471278
rerun: python3 /root/scratch/poc-b242/probe.py

s3 v1 (33 bytes) grabbed at t1; the store serves s3 v2 (40 bytes) at t2. A fresh unpinned agent grabbing "s3" installs 40 bytes with no signal; the same phrase named both capabilities. A pinned phrase (pin = sha256(v1)) reads PIN-REFUSED:s3 and installs nothing. The pin restores exactness by carrying the bytes' identity alongside the name — the bank's manifest `sha256:` convention is exactly this discipline (b229 r3 at capability layer).

## claim: the-freshness-asymmetry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b242
commit: 2471278
rerun: python3 /root/scratch/poc-b242/probe.py

s11 invented after t0. Push, provisioned at t0, cannot complete [s11] — structurally absent, no mechanism exists, stall at step 0. Pull grabs s11 and completes. The harbor's inventory is frozen at provisioning time; the store's is not. The asymmetry is permanent for push — no operation available to the push agent closes it. This is "the environment doesn't have to anticipate the mission" made mechanical.

## claim: the-add-is-persistence
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b242
commit: 2471278
rerun: python3 /root/scratch/poc-b242/probe.py

Two missions back-to-back with a persistent installed set: A fetches 3, B fetches 2 (s3 reused), total 5 = |union| of needed skills; ephemeral agents pay 6 = the per-mission sum; push dead mass over the union is 50. "How he keeps it" is the amortization: grab converts pull's per-mission sum into a cumulative union — every grabbed skill is push-provisioning for all future missions that name it.

## claim: the-phrase-vouches-nothing
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b242
commit: 2471278
rerun: python3 /root/scratch/poc-b242/probe.py

Poison the s7 doc (44 -> 46 bytes) before the first grab: mission A completes, the completion bit identical to the honest run, no signal in any event. The phrase carried no checksum; the name resolved; the bytes were wrong. The pinned variant refuses at s7. The phrase is a name, not a signature — attestation or a pin closes meaning (b186/b204 receipt law at capability layer).

## Falsification

Any edit to the masses, the mission sets, FETCH_COST, the phrase prefix, or run_mission stall semantics re-runs the battery: a miss falsifies the corresponding law. Most exposed: the-name-is-a-mirror (dies if store replacement keeps byte-identical mass) and the-freshness-asymmetry (dies if push is given any post-t0 acquisition path).
