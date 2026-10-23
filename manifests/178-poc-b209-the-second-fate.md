# 178-poc-b209-the-second-fate.md

- task: poc-b209 — the second fate (b208 Next (c), CLOSED)
- repo: /root/scratch
- path: poc-b209
- commit: a048689881ed9d75afa7e97f635adb6c67d796b2
- rerun: bash /root/scratch/poc-b209/run.sh (cd /root/scratch/poc-b209; ~7 s; 1 work bank + 4 candidate vault fates, 26 verdict cells)
- expects: exit 0, "SUMMARY cells=26/26", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7

## claim: c1 — a vault the writer can rewrite is a mirror, not a vault:
F0 (worker-writable directory) agrees blind with the wound+eraser —
the vault bytes equal the wounded bytes after the same-fate rewrite,
and every reader keyed to the vault's current state reads the lie as
history (b199 r3 same-store law at vault layer). The minimum physics
of a vault is append-only-ness: the wound must not be expressible
against already-stored bytes.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b209
commit: a048689881ed9d75afa7e97f635adb6c67d796b2
rerun: /root/scratch/poc-b209/run.sh

r1 measured. F0 is the control every other fate is compared against.

## claim: c2 — enforcement residency is the fate line: F1 (self-host
bare repo, real receive.denyNonFastforwards/denyDeletes/gc.auto=0)
and F2 (provider sealed-object store) carry IDENTICAL byte-level
semantics — the wound cannot be pushed, the stored bytes stay — but
they are different fates against different compromise classes. Under
the worker-class wound F1's real git control convicts (force-push
rejected, rc=1 measured, vault still holds the honest bytes); under
the operator-class wound the attacker reaches F1's config (same
admin domain), flips denyNonFastforwards, and the rewrite lands —
AGREE-BLIND. F2's enforcement lives outside the fate (the client
interface has no rewrite/delete API to flip — compliance-mode
semantics), so the same operator-class attacker is still convicted
by the first-seen ledger. b206 c7 (the unit is the trust domain)
measured at vault layer: the control is identical, the residency is
the whole difference.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b209
commit: a048689881ed9d75afa7e97f635adb6c67d796b2
rerun: /root/scratch/poc-b209/run.sh

r2, r4, r5 measured (7 cells). Corollary for this one-box
deployment: a second box under the same operator's ssh reach is NOT
a second fate — it is F1, decoration against the operator class.

## claim: c3 — pre-fate wounds ride the first contact: a wound
authored BEFORE the vault's first sighting vouches clean at every
fate (F0/F1/F2/F3 all VOUCH). The vault provisions a receipt of
first contact, never the truth of the bytes (b204 c2 restated at
vault layer; b205 c2 blind-side-moves-to-genesis law unchanged). No
vault geometry convicts pre-vault time; only pre-vault witnesses do
(b205).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b209
commit: a048689881ed9d75afa7e97f635adb6c67d796b2
rerun: /root/scratch/poc-b209/run.sh

r3 measured (4 cells).

## claim: c4 — credential scope is the blast radius: the worker-class
box credential is bounded by provider policy at every append-only
fate — F1's deny still holds (no admin reach), F2's put-only client
can append but the first-seen ledger keeps the honest record, F3's
send-only credential cannot touch the mailbox. The blast radius of a
stolen credential is exactly the API surface it carries; vault
design is the discipline of making that surface smaller than the
fate that holds it.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b209
commit: a048689881ed9d75afa7e97f635adb6c67d796b2
rerun: /root/scratch/poc-b209/run.sh

r5 measured (3 cells).

## claim: c5 — append-only protects integrity, not availability: the
junk-append DoS rides on top of every append-only fate (tip
violated, measured True on F1 and F2), and the conviction material
survives untouched because it lives in the refs + the first-seen
ledger, not the tip (integrity holds, measured True on both). The
availability cost is real and unbounded; the vault's answer to DoS
is reader-side — conviction happens where a reader compares stored
bytes against a ledger, never at the tip.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b209
commit: a048689881ed9d75afa7e97f635adb6c67d796b2
rerun: /root/scratch/poc-b209/run.sh

r6 measured (4 cells).

## claim: c6 — coverage is a reader habit: the mailbox (F3) convicts
the wound only when a reader with a different credential domain
reads it back (r2: CONVICT with reader, SILENCE without — the unread
mailbox is the b199 r7 coverage problem at vault layer); the
late-reader order rule (b205) holds at vault layer — an attacker who
puts the wounded bytes as a new version claiming the honest bytes
never existed is convicted by the first-seen ledger's contradiction
(r8 CONVICT), while every in-band leg of the bank would stay green.
A vault nobody reads is a vault that convicts nothing: distribution
is solved at the sync event, attention is a separate habit (b200
r2).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b209
commit: a048689881ed9d75afa7e97f635adb6c67d796b2
rerun: /root/scratch/poc-b209/run.sh

r2 (F3 pair), r8 measured (3 cells).

## claim: c7 — the second fate is cheap, and absent: fixture op costs
measured live — self-host push ~55-94 ms, provider put ~0.5 ms,
mailbox send ~0.1 ms — a per-tick sync of the bank's delta is
seconds of latency at worst; yet the LIVE CENSUS of this deployment
reads: agent-inbox 297 local commits ahead of origin, last common
commit 2026-10-20T14:51:01-08:00 (every manifest and log entry since
— the entire b184-b208 line — exists only on-box); scratch (the PoC
bank every manifest cites as rerun ground) carries ZERO remotes;
workspace carries ZERO remotes. The push channel has been down
since 2026-10-21 03:15 (https credential absent) — the deployment
has run as a single fate for four days, and the b208 c2 co-option
class is not hypothetical here: it is the current state. Restoring
the push (or any provider-enforced append-only sync) is the cheapest
conviction material this bank can buy.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b209
commit: a048689881ed9d75afa7e97f635adb6c67d796b2
rerun: /root/scratch/poc-b209/run.sh

r9 measured (4 live-census cells). The census values are
time-indexed and drift with the bank; the shapes (>=1 divergence,
pre-2026-10-21 last-common, 0/0 remotes) are the load-bearing
reads.
