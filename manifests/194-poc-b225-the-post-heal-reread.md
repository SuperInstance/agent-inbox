# 194 — poc-b225: the post-heal re-read — b224 Next (c2) asked whether a post-heal re-read of the whole bank against the vault copy (b210 reader) would close the same-revert-detected-twice question the repair leg leaves open: healed-this-tick vs attention-ledger — is the heal itself vault-diff-able attention? Geometry: fixture store (git repo) + vault/ (committed-copy store, probe-managed) + state/ (verifier-held, outside the store) + DEPLOYED tick-sweep v2.3 driven by subprocess at pinned --tag values; vault discipline under test = committed-only sync (vsync ingests git show HEAD bytes, the push-time sync sim); a probe-side vault comparator (vdiff, b210 reader semantics: working bytes vs vault bytes per tracked file) yields VMATCH / VAULT-CONFLICT / VAULT-MISSING-class rows. Two honest-ledger rounds: PASS-1 predicted the vault BLIND to the open uncommitted wound (c3) and measured VAULT-CONFLICT — root cause is the comparator reading WORKING bytes, so open divergence is visible in real time (detection latency is the cadence, b210 r2); the correction sharpened the claim and motivated companion cell c3b (an honest in-flight edit reads the IDENTICAL CONFLICT — divergence-class, not wound-class, b186) — PASS-2 28/28 HIT, E0 triple byte-identical, rerun-from-committed tree-clean

- date: 2026-10-24 09:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b225 (subdir of scratch superrepo; fixture/ rebuilt by probe, gitignored)
- commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
- rerun: /root/scratch/poc-b225/run.sh
- expects: exit 0, "E0: triple byte-identical PASS", "BATTERY 28/28 HIT"
- note: no candidate tool change this tick — the question is a design verdict on the proposed post-heal vault re-read. Headline: the HEAL EVENT is not vault-diff-able. c2 zero-signal: a wound+heal cycle leaves the vault comparator output byte-identical to never-wounded baseline (post-heal VMATCH == baseline VMATCH); c3/c3b: the vault sees uncommitted DIVERGENCE in real time (working bytes vs vaulted committed bytes — same class as the sweep's own CONVICT, byte-indistinguishable between wound and honest edit); c4: the vault's DISTINCTIVE class is committed drift across syncs (stale vault convicts the committed wound; latency = sync cadence, b210 r2 at vault layer); c5: the repair leg is its own post-heal comparator (internal FILE MATCH + working==HEAD==vault transitive) — a full-bank post-heal vault re-read adds no coverage; c6 mirror bound: a vault fed WORKING bytes while wounded (working-tree sync discipline) ingests never-committed bytes and post-heal convicts the HEALED HONEST state (VAULT-CONFLICT on honest bytes while the sweep layer reads green) — the b209 mirror at vault layer, vault_discipline_committed_only; c7 the detected-twice question answered: the wound+heal event is detected exactly ONCE (one read.log REPAIR line), remembered by the arrival ledger (both shas retained, max seq = honest tip, b224 c10), and ZERO times by the vault layer; c8: diff-ability of the heal requires a pre-heal evidence-preservation WRITE (wound-bytes snapshot to attention/) — a comparator alone can never recover evidence the heal erased. Deployment verdict: DO NOT build the post-heal vault re-read — it is blind as attention (zero signal) and redundant as verification (the leg's internal post-repair MATCH already closes working==HEAD); heal attention stays verifier-side (read.log + arrival ledger), the vault stays a committed-copy drift comparator. The same-fate bound applies verbatim until the push channel returns (credential absent since 2026-10-21 03:15).

claims: e0-geometry, c1-baseline, c2-zero-signal, c3-divergence-class, c4-committed-drift-class, c5-leg-is-own-comparator, c6-vault-mirror-bound, c7-detect-once-remember-forever, c8-preservation-is-a-write

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

Fixture store (git repo) + probe-managed vault/ (committed-copy store)
+ state dir outside the store (b211 r5) + DEPLOYED tick-sweep v2.3
driven by subprocess at pinned --tag values and pinned GIT_AUTHOR/
COMMITTER_DATE. Two vault disciplines under test: committed-only sync
(vsync ingests git show HEAD bytes — the honest push-time discipline)
and the mirror discipline (vfeed_working ingests working-tree bytes —
measured as a negative class in c6). A probe-side comparator (vdiff,
b210 reader semantics) compares working bytes vs vault bytes per
tracked file. 28 battery cells across 8 scenarios: c1 baseline sync,
c2 wound+heal zero-signal, c3/c3b open-divergence and its honest-edit
twin, c4 committed drift across a stale vault, c5 leg-internal
verification, c6 mirror poisoning, c7 detect-once-remember-forever,
c8 preservation write. Predictions written before measurement; two
honest-ledger rounds (one prediction defect caught and corrected);
final pass 28/28 on all three pinned-clock runs, diffs clean.

## claim: c1-baseline
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

Baseline: genesis sweep, one honest accepted append, committed-only
vsync — the vault copy holds exactly the committed bytes (c1.vault-is-
committed asserts byte equality against HEAD content) and the
comparator reads every tracked file VMATCH. The honest steady state
of the b210 reader against a committed-copy vault: green rows,
nothing else. Every later scenario's zero-signal claim (c2, c7) is
defined against this row set.

## claim: c2-zero-signal
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

The headline: an uncommitted pure-revert wound fires the deployed
repair leg (REPAIR, post-repair FILE MATCH, tick exits 0 self-healed)
and the post-heal vault re-read is byte-identical to the never-wounded
baseline — every file VMATCH, and the row set equal to c1's row set.
The wound+heal cycle leaves ZERO vault-side signal. Whatever a post-
heal re-read records, it records the same thing as no-event: the heal
is not vault-diff-able attention. Attention to the heal exists only in
verifier-side ledgers (the read.log REPAIR line and the arrival
ledger's retained sha history).

## claim: c3-divergence-class
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

PASS-1 predicted the vault blind to the open uncommitted wound; the
honest ledger caught the MISS and root-caused it: the comparator reads
WORKING bytes, so an open wound — divergence present at read time —
reads VAULT-CONFLICT in real time (detection latency is the cadence,
b210 r2, at the vault layer). The correction sharpened rather than
broke the claim, via companion cell c3b: an honest in-flight edit
reads the IDENTICAL VAULT-CONFLICT (sweep convicts it as FRESH-class
at the same pass, and the honest commit+accept+sync round trip closes
it to VMATCH). Vault CONFLICT is therefore a divergence class, never a
wound class — bytes-not-truth (b186) holds verbatim at the vault
layer. The vault adds no wound-naming power beyond the sweep's own
byte ledger for the uncommitted class.

## claim: c4-committed-drift-class
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

The vault's DISTINCTIVE detection class is committed drift between
syncs: a committed wound against a stale (pre-drift) vault reads
VAULT-CONFLICT at exactly the drifted file while the sweep layer reads
REPAIR-N/A-COMMITTED (the reference itself moved; only a key-side
re-mint heals, b223 c8) — and one vsync closes the row to VMATCH.
Latency is the sync cadence by construction (b210 r2 at vault layer).
This is the only class where the vault comparator sees something the
per-tick sweep does not already see at the working-tree layer.

## claim: c5-leg-is-own-comparator
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

As heal-verification the post-heal vault re-read is redundant: the
repair leg already prints the post-repair FILE MATCH (internal
re-read after git restore, b224 c1), and under committed-only vault
discipline working==HEAD==vault holds transitively (c5.transitive
asserts byte equality of healed working bytes against the vault copy).
The full-bank re-read is a strictly weaker duplicate of the leg's own
check — it buys zero coverage for one extra sweep.

## claim: c6-vault-mirror-bound
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

The mirror bound at vault layer: a vault fed WORKING bytes while a
wound is open (working-tree sync discipline) ingests never-committed
bytes as if banked — after the leg heals the store to the honest tip,
the poisoned vault reads VAULT-CONFLICT on the HEALED HONEST state
while the sweep layer reads fully green (convict=0, flags=0). The
vault has become a witness to bytes that never became bank content;
conviction material poisoned at ingest convicts honesty thereafter
(b209 c1 / b206 c3 at the vault layer). Corollary law:
vault_discipline_committed_only — the honest vault ingests committed
state only, and uncommitted divergence is the sweep layer's class.

## claim: c7-detect-once-remember-forever
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

The same-revert-detected-twice question, answered: the wound+heal
event is detected exactly ONCE — one read.log REPAIR line at the tick
of the heal, and the next steady tick reads convict=0 flags=0 with no
second record anywhere; it is REMEMBERED by the arrival ledger (both
the wound sha and the honest tip retained, max seq = honest tip —
b224 c10 repair-heals-bytes-not-history holds verbatim); and it is
detected ZERO times by the vault layer (post-event rows byte-identical
to baseline). Detection lives verifier-side; the vault never detects
the event even once, let alone twice.

## claim: c8-preservation-is-a-write
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b225
commit: 2eb971e93a940638c2b6e74fa634b02d8e2995ad
rerun: /root/scratch/poc-b225/run.sh

Diff-ability of the heal requires a pre-heal evidence-preservation
WRITE: snapshotting the wounded bytes into an attention/ store before
the restore makes the wound byte-addressable after the heal (the
snapshot holds exactly the wound bytes, distinct from the healed
state), while without the write (c2's shape) no attention record
exists anywhere. A comparator alone can never recover evidence the
heal erased — preservation is a write act, not a diff. Any future
--preserve-wound design is an opt-in attention write with the same
composition discipline as the repair leg itself (refusal geometry,
writes-nothing-on-refusal, b224 c6).
