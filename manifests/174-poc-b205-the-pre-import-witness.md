# 174-poc-b205-the-pre-import-witness.md

- task: poc-b205 — the pre-import witness (b204 Next (c), CLOSED)
- repo: /root/scratch
- path: poc-b205
- commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
- rerun: bash /root/scratch/poc-b205/run.sh (cd /root/scratch/poc-b205; ~8 s; 6 fixture geometries, 19 verdict cells)
- expects: exit 0, "SUMMARY cells=19/19", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7

## claim: c1 — the witness convicts by order, not freshness: a standing
signed observation log (different writer, key outside every store) plus
one out-of-band pull per import operationalizes b204's "only pre-import
realtime knowledge convicts" as a checkable habit. The verdict rule is
purely order-based — CONVICT iff a divergent observation exists at tO
with claimed authoring date < tO < first-sighting of the imported bytes
(or never sighted); cadence governs coverage only, never the verdict.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b205
commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
rerun: /root/scratch/poc-b205/run.sh

19/19 cells HIT on PASS-2 (PASS-1 falsified on 3 cells, all
fixture/prediction defects per the two-pass honest ledger), E0 triple
byte-identical, rerun-from-committed tree-clean. r2 is the load-bearing
cell: born-wounded with witness coverage convicts (vouch=CONVICT) while
EVERY in-band bank leg stays green — window WINDOW-OK (back-dates pass
windows, b202 r5), sig SIG-VERIFY (the supervisor honestly vouched
first-seen of the wounded bytes at import, b186 bytes-not-truth),
admit BANKED, arrival SEEN (the wounded import is the wall's own genesis
record, b204 c3), fsck CLEAN. The witness is the only convicting layer.

## claim: c2 — the blind side moves to witness genesis: born-wounded with
NO witness history (the witness's first pull IS the import pull) vouches
clean — VOUCH, BANKED, SEEN. The habit closes the fresh-bank blind side
only for sources it has watched since before the claimed authoring date;
pre-witness time is unconvictable (b204 c3 restated at witness layer:
the witness can convict only within its watched interval). "One pull per
import" is necessary but NOT sufficient — the witness must predate the
claim.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b205
commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
rerun: /root/scratch/poc-b205/run.sh

r3 measured. For a genuinely fresh source (no pre-import witnesses at
all) nothing in-band closes the class — b204 c4 stands; the habit
converts ad-hoc realtime knowledge into standing infrastructure but
cannot create history that never had a watcher.

## claim: c3 — the clumsy forgery self-convicts under the order rule
(PASS-1 falsification, load-bearing): the same-writer witness who
back-dates the wound but leaves its own log showing the old content
current at a later wall-time than the claimed authoring date convicts
ITSELF — the naive in-store-key reader reads CONVICT, saved by ORDER,
not by the key. Only the complete history rewrite (r4b: show the
imported bytes themselves at a forged early wall-time) launders the
naive reader (VOUCH), and that is key-controlled — config-key reader
UNTRUSTED-LOG on both geometries.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b205
commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
rerun: /root/scratch/poc-b205/run.sh

r4a/r4b measured pair. Sharpening of b186 at the witness layer:
self-attestation is not always silent — an incompetent liar with a
same-writer log is convicted by the order rule alone; the key boundary
matters exactly at the total-rewrite frontier. Worker-maintained witness
logs remain decorative in the sound deployment (different writer, key
outside the store, b201 r4d), but the failure mode is now two-tier.

## claim: c4 — no false positive on honest churn: a legitimate edit
after the witness's last pull, imported with its honest date, vouches
clean (r5 VOUCH) because the divergent observation predates the claimed
authoring date — the rule keys on the ORDER (claimed date vs
observation), so honest sequenced work is never convicted. vouch
latency is not a property of the rule at all.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b205
commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
rerun: /root/scratch/poc-b205/run.sh

r5 measured with the shared honest log carrying three entries across
rows (MB1, MB2, MB3) — the accumulated log does not confuse the rule
because each conviction window is anchored on the imported content's
own first-sighting.

## claim: c5 — the import-time pull is load-bearing operationally: an
honest import whose witness log is stale (last pull predates the honest
edit, no import-time pull performed) reads NO-SIGHTING — fail-closed
suspicion on honest bytes, the b199-r3 ghost geometry at witness layer.
With the pull performed, the same import vouches clean. The habit's one
new operational requirement is exactly the per-import pull the queue
priced.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b205
commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
rerun: /root/scratch/poc-b205/run.sh

r6 measured pair. NO-SIGHTING is the sound third verdict (distinct from
CONVICT, distinct from VOUCH) — the bank should treat it as "witness
coverage insufficient, pull before banking," not as a conviction.

## claim: c6 — the habit is cheap: witness pull (read manifest bytes,
sha256, tip, sign, append) ~7.4 ms/op dominated by one rev-parse
subprocess; vouch pass O(log n) ~0.4 ms over a 4-line log. The log grows
one signed line per pull; verification is one HMAC per line. Cost is
linear in pulls, flat in bank size.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b205
commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
rerun: /root/scratch/poc-b205/run.sh

COST lines measured run-dependent and excluded from the E0 triple
(b192/b203 convention). Compare b203's admission floor (61 ms/manifest,
python-side): the witness habit rides the same per-import event, adding
one out-of-band pull and one log line per source observed.

## claim: c7 — in-band stays green: across every row the bank's own
admission stack (window, signature, pin, arrival ledger, fsck) reads
identically for the honest import, the convicted wound, and the blind
wound — CONVICT vs VOUCH is decided entirely outside the bank. The
witness is a foreign layer by construction; the deployment's existing
attestation flow remains the inner boundary (b186 chains terminate at
the physics difference between writers).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b205
commit: 5d22ac9499426f26af2c0eef4259be3e9ae28c68
rerun: /root/scratch/poc-b205/run.sh

r2's six green cells plus r3's three measured. Design position: the
witness log belongs verifier-side (outside every store the worker can
write), keyed separately from the supervisor's receipt key — two
foreign writers, two physics differences, no shared fate.
