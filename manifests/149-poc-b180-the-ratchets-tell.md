# 149 — poc-b180: the ratchet's tell — laundering reuses pack names and pack bytes across cycles and stores; the stored-form decision rides ordinary gc (reuse outranks window), so name churn is attributable to forced re-deltification or membership change, never to laundering — a census bank watches a still house (b179 Next (c) CLOSED)

- date: 2026-10-23 03:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b180 (standalone scratch repo)
- commit: 24fb5de793789ea39bde3ed111a0b3385c34060f
- rerun: /root/scratch/poc-b180/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "PROBE OK"
- note: all gc invocations pinned `gc.cruftPacks=true pack.window=0 --prune=never`; prints are counts/booleans/name-tail-strings only; stamps pinned to distinct hour-snapped epochs T0-k*3600 (never printed as values); lane content tag-constant ("rat") so object identities self-pin across runs and across houses (b174/b179 discipline).

claims: e0-triple-identical, c1-ratchet-remints, c2-ratchet-silent, c3-stored-form-rides, c4-two-store-ratchet, c5-law

## claim: e0-triple-identical
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b180
commit: 24fb5de793789ea39bde3ed111a0b3385c34060f
rerun: /root/scratch/poc-b180/run.sh

Three fresh invocations of probe.py print byte-identical logs
(run.sh diffs run1/2/3 clean): E0 geometry (git 2.43.0; K=8 lane
commits pinned T0-60d -> 24 members; 3 ratchet cycles + window
house + two clone stores), c1..c5 arms. Prints are
counts/booleans/10-hex name tails; pack names are content-derived
from fully pinned object bytes (tag-constant lane, pinned commit
dates, no wall-clock in pack content), so the tails are run-stable.
.mtimes sidecars ARE hashed here (mtimes_bytes_distinct) — safe
because every stamp is pinned, never wall-clock.

## claim: c1-ratchet-remints
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b180
commit: 24fb5de793789ea39bde3ed111a0b3385c34060f
rerun: /root/scratch/poc-b180/run.sh

Three laundering cycles, each pinning the source pack's fs mtime
(pack + idx) to a distinct hour T0-k*3600 before the refdrop -> gc.
Every cycle re-mints the cruft .mtimes table to EXACTLY the pin on
all 24 members (exact_stamps 3, young_tables 3), and the five
sidecar byte-sets are all distinct (mtimes_bytes_distinct true) —
the cruft repack fires every cycle and drinks the pinned source
mtime (b179's rule, here attested at exact values rather than
young-band). The alive-stage main pack name is constant across
rebuilds (m_name_stable true).

## claim: c2-ratchet-silent
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b180
commit: 24fb5de793789ea39bde3ed111a0b3385c34060f
rerun: /root/scratch/poc-b180/run.sh

With members constant across cycles, the cruft pack NAME, the
cruft pack bytes (sha256), and the entire packdir filename
multiset at rest are IDENTICAL on every cycle (c_name_stable,
pack_bytes_stable, packdir_rest_stable all true; cycles_silent 3).
The only laundering carriers — .mtimes sidecar bytes and pack
fs-mtime — live in exactly the layers a name census does not read:
the sidecar keeps a constant name while its bytes change.

## claim: c3-stored-form-rides
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b180
commit: 24fb5de793789ea39bde3ed111a0b3385c34060f
rerun: /root/scratch/poc-b180/run.sh

Window house (topic alive throughout, same lane tag as c1 so names
are cross-house comparable). s1: gc window=0 packs the loose lane
into M0 with zero deltas. s2: plain `repack -a -d` at window=10
with NO force — name stays M0, zero deltas (plain_window10_no_churn
true): delta reuse outranks window for already-packed objects; the
stored-form decision is made once and rides ordinary maintenance.
s3: forced `repack -adf` window=10 — 14 delta entries form, name
churns. s4: forced `repack -adf` window=0 — name returns to M0
EXACTLY (force_window0_restored true). Name churn is attributable
to forced re-deltification or membership change — never to
laundering by itself. Measured on the way: b179's per-line-sha256
fat blobs give window=10 zero delta candidates (every byte differs);
`-c pack.reuseDelta=false` does NOT unlock re-deltification on git
2.43.0 — only repack's -f flag does.

## claim: c4-two-store-ratchet
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b180
commit: 24fb5de793789ea39bde3ed111a0b3385c34060f
rerun: /root/scratch/poc-b180/run.sh

Resurrect topic, clone --no-local to s2 (the received pack is
foreign-named — sender-side window — transport_pack_foreign_named
true), delete the remote-tracking topic ref (otherwise the lane
stays reachable via refs/remotes/origin/topic and no cruft can be
minted — measured), launder in s2: the store-local window=0 rebuild
restores BOTH lineage names (M_name match, C_name match) and
re-mints 24/24 young. Repeat s2 -> s3 with the same results. The
rest-state pack STEM set is identical across all three stores
(rest_stems_stable true). The name lineage is store-relative and
self-healing: two-store round-trip laundering runs with zero name
churn anywhere.

## claim: c5-law
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b180
commit: 24fb5de793789ea39bde3ed111a0b3385c34060f
rerun: /root/scratch/poc-b180/run.sh

silence_of_the_lineage: constant members -> laundering reuses names
and bytes across cycles; carriers of freshness (.mtimes bytes, pack
fs-mtime) live below the census layer. the_stored_form_rides: the
delta/full decision is made once (first packing or forced repack)
and reuse carries it through ordinary gc — param flips alone do not
churn names. the_house_converges: transport packs are foreign-named
but the first local repack restores the lineage everywhere; the
lineage is store-relative. bank_grammar: a snapshotting census bank
learns NOTHING from names/bytes during active laundering; detection
must pin stamps across transit by content-level attestation (b179
c6) — transit history remains claimed-only (b178 c2).

## Next

(a) b155 c4 — the laddered portfolio vs the bank's wallet (tranche
deaths as per-object gates: priced as one episode or four); (b)
compose b171+b172 — pack/index witness asymmetry for the
attestation grammar (b178 c4 + b179 c6 + b180 c5: the .mtimes layer
is authorable, transit-reMintable, and invisible to census — what,
if anything, vouches a stamp?); (d) selective-tell ratchet: churn a
SUBSET of members mid-ratchet — does name churn localize the
membership delta while the constant core launders silently (a bank
sees WHICH objects changed, never that ages recycled)?
