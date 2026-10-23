# 176-poc-b207-the-fleet-census.md

- task: poc-b207 — the fleet census (b206 Next (c), CLOSED)
- repo: /root/scratch
- path: poc-b207
- commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
- rerun: bash /root/scratch/poc-b207/run.sh (cd /root/scratch/poc-b207; ~10 s; 1 fleet store + 2 sources + 2 banks, 35 verdict cells)
- expects: exit 0, "SUMMARY cells=35/35", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7, c8

## claim: c1 — the census closes the mapping table the bank cannot see:
frozen fleet artifacts (keys/* + mapping) get the b201 pin+sig + b202
freshness-WINDOW treatment, store-native dates; cross-date drift trips
the WINDOW leg first (grammar-before-keys, b202 r2 restated at fleet
layer: UNBANKED-WINDOW on a mapping edit with no re-pin); same-date
drift rides past the window to the PIN leg (CONVICT-HASH). The window
is a clock, not a comparator — events landing inside one store-native
date cannot be ordered by it (b185 one-clock at fleet layer).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

r1+r2+r5 measured, 35/35 cells HIT on PASS-2 (two-pass honest ledger:
5 cells falsified on PASS-1, root-caused, corrected — corrections
recorded per claim). Leg division measured: WINDOW catches cross-date
drift (the common case — round trips take time), PIN catches same-date
drift and stale re-pins. The census is the out-of-store comparator for
exactly the object class b206 c3 flagged as self-referential.

## claim: c2 — a drifted mapping is an availability casualty, never a
silent pass: the honest B log read under the drifted map (B keyed with
K_A) returns UNTRUSTED-LOG; under the correct config the same bytes
vouch VOUCH; the in-band bank stays green throughout (BANKED, fsck
CLEAN). The witness layer composed with a bad mapping fails closed in
exactly the direction b206 c2 measured — key confusion degrades
availability, never integrity.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

r2 measured. Composes b206 c1/c3 one level up: the forgery that rode
inside the witness layer now attacks the frozen TABLE, and the census
— not the bank, not the witness — is the layer that convicts it.

## claim: c3 — the living-log pin is a false-alarm generator: a
byte-pin over an append-only witness log MISMATCHes on honest churn
(every import appends). The honest pin shape for living objects is
their verification material — kid + signature chain (LOG-VERIFY holds
across appends) — plus a keyseq checkpoint where STALE is the honest
third state (coverage ledger, b202 arrival-ledger shape at fleet
layer), closed by re-checkpointing. Byte-pins are for frozen artifacts
only: the census pins KEYS and TABLES, never LIVING LOGS.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

r3 measured (load-bearing row). Control row: untouched frozen artifact
still matches its pin — pins are not broken per se; living targets
are. This is the fleet-layer sharpening of b202's WINDOW-over-PIN
grammar: freshness legs for living objects, content legs for frozen
ones.

## claim: c4 — the re-pin is an event, not a diff: store-native path
dates record LAST-DIFF, not event time. A content-identical re-pin
(repair restores the original bytes) produces an empty change-set; git
silently refuses the commit and the census date can never advance past
the drift — even --allow-empty cannot help, because an empty commit
touches no path and a path-dated window never sees it. The round tag
must ride IN CONTENT: the date rides the diff, or the file date lies
silent.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

PASS-1 falsification, root-caused to this law. b203's empty-commit
precedent ("git needs --allow-empty to even mint the laundering
commit") sharpened at fleet layer: --allow-empty mints a commit but
not a FILE DATE — for path-dated freshness legs, in-content round
tags are the only honest clock. The census file therefore carries
"round: <date>" and every re-pin is a real diff.

## claim: c5 — the census writer-set: self-re-pin after drift is HEAD
self-consistent to a reader keyed with the writer's key (VERIFY) and
CONVICT-SIG to the supervisor-keyed reader — b201 r3/r4c and b199 r3
at fleet layer; stripping the sig fails closed (UNTRUSTED-MISSING);
history convicts pre-prune (the pre-drift pinned bytes sit at HEAD~).
Supervisor-key sig over (pin, attestation-date) is the closing shape;
the fleet dir is verifier-held by construction.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

r4 measured, all four sub-cells. The same-writer problem does not
recur at fleet layer the way b199 r3 found at doc layer — because the
census is a LIST of objects held outside every store it lists, the
writer-set separation (supervisor vs worker) is achievable by
construction rather than by discipline.

## claim: c6 — rotation under the census: the honest round trip is 4
commits (keys+mapping edit, re-witness under the new key, census
re-pin, re-sig) and lands VERIFY with the rotated key vouching VOUCH.
Rotation WITHOUT re-pin is loud at the census (CONVICT-HASH when the
drift lands inside a fresh date, UNBANKED-WINDOW across one) but the
witness layer is unaffected — availability rides the config, not the
census. The census is a comparator, not a gate.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

r5 measured. Design consequence: the census may lag honest rotation
without ever vouching for the stale state — a lagging comparator
degrades freshness reporting, never integrity. Re-pin cadence is an
operational choice, not a security invariant.

## claim: c7 — meta-pin recursion terminates at the provisioning
ceremony: a same-key meta-pin over the census adds zero conviction
classes (drift + re-pin both layers → both VERIFY; self-consistency
achievable, b202 r3 at meta layer) and doubles every round-trip cost;
a different-key meta is the same geometry one level up (wrong-key
reader: CONVICT-SIG). The recursion terminates not by pin depth but
by physics: the anchor is the key held outside every store
(b185/b186 chains_end_at_physics_difference).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

r6 measured. Census-of-census is ceremony without conviction — the
measured verdict inventory across r1–r6 (PIN under writer-set
separation, SIG under wrong key, WITNESS-ORDER) already enumerates
every conviction class available to the substrate; a meta layer can
only re-express them.

## claim: c8 — the census fails closed on growth, and semantic drift
rides uncovered prose: a new fleet object under keys/ with no census
entry trips CONVICT-HASH (frozen_entries() enumerates the live dir;
admission-before-banking at fleet layer, b188) — fleet growth must be
census-admitted before it means anything. Prose re-mapping meaning in
a file OUTSIDE the store reads VERIFY at both census and witness —
the census closes only what it lists; meaning rides attestation, not
pins (b186 bytes-not-truth at fleet layer).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b207
commit: 558f5e054db7ba5437e997ade410cfa69fc0d254
rerun: /root/scratch/poc-b207/run.sh

r7 measured — the growth-fails-closed behavior was itself a PASS-1
finding (the drift vehicle placed inside keys/ convicted at the pin;
moved outside the store it reads VERIFY, which is the honest
statement of the coverage boundary). r8 census: fleet objects
deployed 0, machine pins 0 — protocol ahead of deployment
(b199/b201 census law holds).
