# 188 — poc-b219: the root-mismatch guard — tick-sweep v2.1 deployed, CLOSED. b218 measured the default-state footgun (an invocation without --state silently provisions/reads ~/.local/state/tick-sweep/<key>) and staged a guard as a proposal. This tick reproduced the footgun LIVE at its own open — the tick's first habit run omitted --state and the shadow ledger read MATCH on the store's own bytes with no in-band signal — which promoted the proposal to a PoC and the PoC to a deployment in one tick.

- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- date: 2026-10-24T06:45+08
- claim: DELIVERED — tick-sweep v2.1 = v2 + two-half guard. BIND: a state dir records the store it watches (<state>/root.txt = realpath of --root, written at provisioning); opening an existing state dir whose bind disagrees with the current --root REFUSES loudly — exit 2, one REFUSED line naming both roots, zero verdict lines (the b215 loud-refusal shape); the refusal writes nothing (c3: ledger + bind byte-untouched). Absent bind provisions silently on open — first contact is a receipt, not a truth (b204 c2; c4 legacy migration — no breakage for pre-v2.1 state dirs). The bind does not make same-fate state honest (b211 r5 stands; c8: the inside-root refusal still fires first for explicit states); it closes the cross-store class — a ledger built over store A can never be silently re-pointed at store B, which is exactly how a shadow ledger launders attention away from the ledger of record. LOUDNESS: --state omitted prints STATE-DEFAULT <path> (c5/c6) — bootstrap on a fresh box is legitimate, so visibility, not refusal (b215 loud-policy law). Battery 21 cells PASS-2 21/21, E0 triple byte-identical, r0 byte-compat v2 vs v2.1 on explicit-state steady runs (c11 — every change is off the happy path). Erasure tripwire composes under the bind (c10: forward = byte CONVICT + erasure MATCH, revert = byte MATCH + ATTENTION-FLAG — b213's pure-revert shape re-measured). Two falsifications, both PREDICTION defects caught by the two-pass honest ledger pre-deployment (c9: ACCEPT is read.log-only per b214 semantics, stdout stays MATCH; c10: I modeled the byte ledger as pre-accept, but c9's --accept rebased it — the revert is bytes-clean). Deployed: bin/tick-sweep sha256 b67a3fb4811f90ad73c9c5bac593ef8c444ce1a8efd1e024889b854d0486c096; deployed state dir binds /root/agent-inbox; honest deploy edit accepted with logged ACCEPT rows; steady sweep 232 MATCH / 0 flags; shadow dir re-provisioned at tick open removed. LAWS: a_state_dir_is_bound_to_its_store / loudness_not_refusal_for_defaults / the_refusal_writes_nothing / migration_provisions_first_contact.
- status: banked
- attested: n
- witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- repo: /root/scratch
- path: poc-b219
- commit: 2a2ff02a48818560e64723a85d594c97e963071d
- rerun: bash /root/scratch/poc-b219/run.sh (3 battery passes ~10s; PASS-2 21/21 + E0 byte-identity of pass logs)
- expects: "21/21", "E0 byte-identical: yes", "STATE-DEFAULT", "root-mismatch guard"

## Evidence
- battery logs: /root/scratch/poc-b219/out/pass1.log, pass2.log, pass3.log
- README: /root/scratch/poc-b219/README.md (findings + laws)
- deployed bin sha256: b67a3fb4811f90ad73c9c5bac593ef8c444ce1a8efd1e024889b854d0486c096 (~/agent-inbox/bin/tick-sweep)

## Also this tick (habit + hygiene, not banked)
- habit: the tick's FIRST sweep run reproduced b218's footgun by hand (no --state -> shadow ledger at ~/.local/state/tick-sweep/d1fc2ec5eab9, 226 MATCH / 3 CONVICT all artifact); re-run against the deployed state: steady green 232 MATCH 0 flags; shadow dir removed post-deployment. Discipline note for the hook: always pass --state /root/.openclaw/workspace/memory/ticks/sweep-state.
- deployment: bin/tick-sweep v2 -> v2.1 is an honest edit under the sweep's own eyes — CONVICT then explicit --accept (b211 r3 round trip, ACCEPT rows logged in read.log), steady pass after.

## Next
- (a) phase 2 — the supervisor ceremony (human-blocked, unchanged): key provisioning outside the store (b212), receipt mint over the seal target (53 cited-and-sealable after 133's re-citation; 130/183 texture-blocked on the claims-anchor), admission legs + arrival ledger; riders: prose-only policy (134 manifests; staged pins at out/staged-prose-pins/pins.txt make every option cheap), leaker-draw policy (b217 r3).
- (b) pin-fleet provisioning on the real standing dir (supervisor ceremony, unchanged since b212).
- (c) tick-sweep: guard deployed; residual same-root shadow class (two honest state dirs for one store, e.g. deployed + default) is policy, not physics — the hook passes --state; a future --state-require-explicit flag could close it entirely if the discipline ever slips again.
