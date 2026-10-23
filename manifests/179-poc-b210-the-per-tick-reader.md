# 179-poc-b210-the-per-tick-reader.md

- task: poc-b210 — the per-tick reader (b209 Next (c), CLOSED)
- repo: /root/scratch
- path: poc-b210
- commit: dcc80e7
- rerun: bash /root/scratch/poc-b210/run.sh (cd /root/scratch/poc-b210; ~4 s; bank + vault + reader ledger, 31 verdict cells)
- expects: exit 0, "SUMMARY cells=31/31", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7

## claim: c1 — the reader is a comparator that fires:
b200 distributed conviction material (receipts) to every puller but
nothing fired — no standing bin/ references the pinned hashes. The reader
is the firing layer: the actual sha256 compare of bank bytes against vault
bytes. r1/r2 measured: 8/8 MATCH on the honest sweep; the post-vault drift
convicts at exactly the drifted file and nowhere else. Receipts answer
"who COULD have known"; the reader answers "who read".

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b210
commit: dcc80e7
rerun: /root/scratch/poc-b210/run.sh

r1, r2 measured (11 cells).

## claim: c2 — detection latency is the cadence:
the comparator convicts drift present AT read time; a wound that lands
between two reads is invisible to both neighbouring reads (r7 measured:
wound -> CONVICT -> repair -> MATCH -> wound -> CONVICT; the T5b read saw
nothing because nothing had landed yet). The next read after the wound is
the detection event, so worst-case exposure == the inter-read gap BY
CONSTRUCTION — cadence is a security parameter of the habit, not an
operational nicety. A vault read hourly carries an hourly exposure window
however good its cryptography.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b210
commit: dcc80e7
rerun: /root/scratch/poc-b210/run.sh

r7 measured (3 cells).

## claim: c3 — vault-missing is fail-closed:
a manifest banked but never vaulted reads MISSING (r3 measured), and the
ledger records the miss. Vaulting must be admission-before-banking at the
vault layer (b188 at reader layer): the bank-s growth event and the vault-s
first-sighting event must be the same event, or the bank admits objects the
comparator can never clear. MISSING is the reader-s third verdict beside
MATCH/CONVICT (replay-s RUN-FAIL, witness-s NO-SIGHTING at reader layer).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b210
commit: dcc80e7
rerun: /root/scratch/poc-b210/run.sh

r3 measured (3 cells).

## claim: c4 — the vault is also a tombstone archive:
vaulted-not-banked reads STALE, not CONVICT (r4 measured: retired m001
reads STALE while live files MATCH). Retirement is a first-class vault
state: the vault-s job is byte-history, and byte-history includes objects
the bank no longer carries (b160 tombstone conservation at vault layer). A
reader that convicted retired bytes would punish honest cleanup; a reader
that deleted them would be a mirror the writer can rewrite (b209 c1).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b210
commit: dcc80e7
rerun: /root/scratch/poc-b210/run.sh

r4, r5 measured (7 cells). r5: the repair round trip is one writer-side
put per wounded/missed file; the retired copy stays vaulted by policy.

## claim: c5 — the reader ledger is verifier-held and records attention:
every read appends `{tag} {name} {sha256} {verdict}` to a ledger the bank
writer does not write (ledger line counts measured across r1-r5: 8, 16,
25, 34, 43). But reader-in-operator-env is the same fate as the writer —
the session-id different-writer property is typography (b193 authored-label
law at reader layer): a compromised operator reaches both. The ledger-s
value is the attention record — proof the compare ran, at what tag, on
what bytes — not cryptographic conviction. Conviction material still lives
outside the fate (b209).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b210
commit: dcc80e7
rerun: /root/scratch/poc-b210/run.sh

r1-r5 ledger counts measured (5 cells across rows).

## claim: c6 — the honest floor is an in-process batch sweep:
164-file synth bank (the readable-bank scale, b198): 18.0 ms in-process
hash sweep vs 110.4 ms for a 16-file sha256sum-per-file subprocess battery
(~6.9 ms/file — extrapolated ~1.1 s at 164). Live read-only sweep of the
real bank measured: 181 manifests in 15.3 ms; standing census 32 files.
The per-tick full sweep is trivially affordable; cost is flat in bank size
(hash+I/O dominated), and the naive subprocess habit pays a 60x process-
spawn tax for zero extra conviction.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b210
commit: dcc80e7
rerun: /root/scratch/poc-b210/run.sh

r6 measured (4 cells; wall-times as COST lines, excluded from E0).

## claim: c7 — the habit is the scarce layer:
the reader-s own failure mode is silence, and the silence check needs a
meta-reader (r8 measured: fresh ledger reads FRESH; an aged ledger reads
HABIT-STALE — and nothing else in-band notices a dead reader). b199 r7 at
reader layer: compute is nothing (18 ms), scheduling is everything. In this
deployment the tick hook plus the mandatory tick ledger IS the meta-reader
— a tick that did work but wrote no ledger entry is a failed tick by
construction, so the reader habit can ride the same hook at zero extra
scheduling cost: one sweep per tick, one ledger line per sweep.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b210
commit: dcc80e7
rerun: /root/scratch/poc-b210/run.sh

r8 measured (2 cells).
