# 173-poc-b204-the-import-receipt.md

- task: poc-b204 — the import receipt (b202 Next (b), CLOSED)
- repo: /root/scratch
- path: poc-b204
- commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
- rerun: bash /root/scratch/poc-b204/run.sh (cd /root/scratch/poc-b204; ~10 s; 13 fixture repos, 31 verdict cells)
- expects: exit 0, "SUMMARY cells=31/31", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7

## claim: c1 — the import receipt provisions the wall: a supervisor-signed
import receipt (first-seen wall provisioned at the import event, key
outside the store) closes b202's fresh-bank blind side from the import
onward — the identical post-import back-date that arrival-records
NEW-HONEST at a fresh bank with no receipt (r3, the caveat reproduced)
convicts ARRIVAL-DIVERGE at a receipt-provisioned fresh-import bank
(r2), with the window leg silent by construction (back-dates pass
windows, b202 r5) and the signature leg as the upper bound
(admit-plain BANKED / admit-signed UNBANKED-SIG).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b204
commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
rerun: /root/scratch/poc-b204/run.sh

31/31 cells HIT on PASS-2 (PASS-1 falsified on exactly one cell,
corrected per the two-pass honest ledger), E0 triple byte-identical,
rerun-from-committed tree-clean. The r2-vs-r3 pair isolates the import
receipt as the closing element: same attack, same dates, the only
difference is the provisioned wall vs the empty ledger.

## claim: c2 — first_seen_is_a_receipt_not_a_truth: the supervisor's
import signature vouches a first sighting, never the honesty of the
bytes. Born-BEFORE-import (the wound precedes the import event):
window OK (the back-date predates the receipt by construction), sig
VERIFY (the supervisor genuinely signed these bytes at import), admit
BANKED, fsck CLEAN — the born-wounded class re-introduced at the import
layer exactly as b202 r7's geometry predicted.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b204
commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
rerun: /root/scratch/poc-b204/run.sh

b186's bytes-not-truth law at the import event: the import receipt
carries the same semantics as every receipt in this series — it vouches
witness-saw-bytes, never bytes-describe-world. A supervisor who signs
first-seen of never-before-seen bytes converts first-sighting into a
receipt; the honesty of pre-import history is not in the signature's
scope.

## claim: c3 — the wall cannot convict its own genesis (the PASS-1
falsification's sharpened law): the arrival ledger's t=0 record IS the
wounded import itself; born-before-import reads arrival SEEN, not
ARRIVAL-DIVERGE — pre-import time is outside the wall's light cone BY
CONSTRUCTION, sharper than b202's caveat phrasing "no wall to diverge
from." The wall moves the blind side; it does not remove it.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b204
commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
rerun: /root/scratch/poc-b204/run.sh

The falsification was load-bearing: the naive prediction NEW-HONEST
(manifest cdate below the wall should diverge) failed because the
presented sha is the wall's own genesis record — SEEN short-circuits
before the wall compare. Any admission-time wall provisioned from the
imported state inherits this: genesis records are self-certifying at
the arrival layer.

## claim: c4 — only pre-import realtime knowledge convicts: the pre-import
puller of the source store (PRE2, an out-of-band pull of SRC2's honest
state before the wound) convicts born-before-import 1/1 on manifest
bytes; the import-time vault AGREES (a post-wound archive is a green
check, b193 archives_only_convict_pre_wound at import granularity);
every in-band leg is green (window, sig, pin, arrival, fsck).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b204
commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
rerun: /root/scratch/poc-b204/run.sh

Same geometry as b190 r5's forge-every-set: the conviction anchor for
pre-import time is a witness set that saw the source before the bank
existed. Cost is linear in honest pre-import witnesses; the bank's
genesis event is the capability boundary, exactly as b186's
chains_end_at_physics_difference predicts one layer down.

## claim: c5 — worker-provisioned walls are self-attestation: a fresh
bank whose import receipt is written with the worker's key, with the key
record shipped inside the store, verifies SIG-VERIFY and banks BANKED
for the naive puller who trusts the in-store record; the config-key
verifier (supervisor key held outside the store, b201 r4d) convicts
UNBANKED-SIG on the same bytes. Key provenance is the anchor at import
layer; the wall must be provisioned by a different writer or it is a
self-receipt (b186).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b204
commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
rerun: /root/scratch/poc-b204/run.sh

This is b201's key-source domain choice measured at genesis: the naive
puller's key read is self-referential (the store vouches its own
verifier), and the fix is deployment topology, not cryptography — the
supervisor key record lives in the verifier's config, never in the
fetched store.

## claim: c6 — the window and the round trip hold at the import layer:
the lazy launder (manifest forward re-dated past the untouched import
receipt) fires first-leg WINDOW / admit UNBANKED-WINDOW before any key
material (b202 r2 geometry, grammar-first at genesis); the honest
post-import edit closes in one re-pin round (edit @D_POST, receipt +
sig @D_POST: WINDOW-OK / SIG-VERIFY / BANKED / arrival NEW-HONEST then
SEEN), same shape as b202 r6 and b201 r6.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b204
commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
rerun: /root/scratch/poc-b204/run.sh

Provisioning cost measured ~0.3 ms/op per name (sign+pin, n=20, COST
line excluded from the E0 diff, b192/b203 discipline): the wall is
cheap to provision at import; the expensive layer remains the writer-set
habit, not the compute (b199 r7's law at genesis).

## claim: c7 — no new physics: the import receipt is a composition of
b186 receipt semantics (receipts vouch bytes-saw, never truth), b190
two-sets-two-clocks / forge-every-set-or-nothing, b193
archives-convict-pre-wound-only, b201 key provenance as anchor, and b202's
arrival ledger — all re-measured at the import event with the genesis
record as the new capability boundary.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b204
commit: ec8a0913babb7c4f25a45b8bf9d9113f219b8e2b
rerun: /root/scratch/poc-b204/run.sh

Net policy shape for fresh-import banks: provision the wall at import
under the supervisor key outside the store (admission = MISSING ->
WINDOW store-native -> SIG config-key -> PIN, b202) + arrival ledger
whose genesis record is the import itself; accept that pre-import time
is convicted only by pre-import witnesses (source-side pullers, vaults
of the source, real-time knowledge); and never let the worker provision
its own wall. The blind side moves to the import event; it never
disappears.
