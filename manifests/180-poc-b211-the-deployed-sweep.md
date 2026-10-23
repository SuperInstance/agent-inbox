# 180-poc-b211-the-deployed-sweep.md

- task: poc-b211 — the deployed sweep (b210 Next (c), CLOSED)
- repo: /root/scratch
- path: poc-b211
- commit: 289d840
- rerun: bash /root/scratch/poc-b211/run.sh (cd /root/scratch/poc-b211; ~15 s; repo-shaped fixture store + verifier-side state + vault, 38 verdict cells)
- expects: exit 0, "SUMMARY cells=38/38", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7

## claim: c1 — deployment provisioning and the firing comparator:
the artifact ships INTO the store (bin/tick-sweep, verbatim copy driven by
the battery) and reads itself as part of the surface. r1 measured: the
genesis sweep records every file NEW and exits clean (provisioning is not
a conviction); the ledger covers all 12 files; the second sweep reads all
MATCH. r2 measured: one appended line to m003 convicts at exactly that
file, exit 1, summary count 1 — the comparator fires at deployment exactly
as it did in the b210 fixture (no fixture->deployment decay).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b211
commit: 289d840
rerun: /root/scratch/poc-b211/run.sh

r1, r2 measured (11 cells).

## claim: c2 — the honest-edit round trip is explicit, never silent:
r3 measured: a CONVICTed file re-bases only under --accept, which logs one
ACCEPT line with old->new sha; post-accept sweep reads MATCH; the ledger
records the new bytes while untouched entries keep their shas. Drift
cannot be cleared by the reading habit itself — repair is a separate,
logged writer-side event (b202 r6 at the deployed layer).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b211
commit: 289d840
rerun: /root/scratch/poc-b211/run.sh

r3 measured (6 cells).

## claim: c3 — growth, retirement, and resurrection are distinct semantics:
r4 measured: a new file reads NEW (arrival record, not conviction) and the
ledger grows; a retired file reads GONE with exit 0 and the ledger RETAINS
its sha (tombstone archive — b210 c4 at deployed layer); the same name
re-arriving with byte-identical content reads MATCH — the tombstone
remembers, byte-history identity survives retirement. A reader that
convicted GONE would punish honest cleanup; a reader that forgot the
tombstone would admit laundering by rename-and-return (measured in the
resurrection cell).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b211
commit: 289d840
rerun: /root/scratch/poc-b211/run.sh

r4 measured (7 cells).

## claim: c4 — the same-fate bound is measured, not assumed:
r5 measured: when the state dir is reachable by the store-writer, a wound
plus ledger rewrite reads MATCH and exit 0 — the mirror class (b209 c1)
reproduced at reader layer; with state held outside the store (the honest
one-box layout), the identical wound reads CONVICT, exit 1. The deployed
default therefore places state outside the swept root and documents the
bound: on one box the sweep records attention + first-seen memory —
conviction material still wants a second fate (b209).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b211
commit: 289d840
rerun: /root/scratch/poc-b211/run.sh

r5 measured (4 cells).

## claim: c5 — vault mode carries b210 semantics unchanged:
r6 measured on a wound-free store with a pre-seeded vault: honest sweep
3/3 MATCH; a vault-only retired file reads STALE (tombstone archive, not
conviction); drift convicts at the drifted file; a banked-not-vaulted
file reads MISSING and exit 1 (fail-closed — b188 at the deployed reader
layer). One artifact, two honest modes: first-seen ledger for the
one-box floor, vault compare where a second fate exists.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b211
commit: 289d840
rerun: /root/scratch/poc-b211/run.sh

r6 measured (6 cells).

## claim: c6 — the habit self-check rides the same run:
r7 measured: a fresh read log reads HABIT FRESH at sweep start; the same
bytes aged past --max-age read HABIT-STALE. The reader's own DoS is
silence and nothing else in-band notices (b210 c7) — the deployed piece
checks the age of the previous attention record before writing the new
one, so a dead habit is visible on the next sweep and rides the tick hook
at zero extra scheduling cost.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b211
commit: 289d840
rerun: /root/scratch/poc-b211/run.sh

r7 measured (2 cells).

## claim: c7 — deployment economics at bank scale:
r8 measured: end-to-end artifact sweep (interpreter start + walk + sha256
+ ledger write) at the readable-bank scale: synth 164-file bank provisions
in ~140 ms and reads steady-state MATCH in ~151 ms; the live agent-inbox
census (read-only, quarantined state): 182 manifests / 32 standing / 4 bin
files, first sweep 223 files in ~160 ms. Live counts are reported as COST
lines, never verdict cells (b203 PASS-2's live-census-leak class). The
per-tick full sweep is trivially affordable end to end — the scarce layer
remains the habit, not the compute.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b211
commit: 289d840
rerun: /root/scratch/poc-b211/run.sh

r8 measured (2 cells; wall-times as COST lines, excluded from E0).
