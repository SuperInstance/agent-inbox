# 148 — poc-b179: the transit stamp — ordinary porcelain write cycles launder graveyard ages: packed unreachable mass is re-stamped with the source pack's wall-clock mtime at cruft time; the lane is asymmetric by residence, the lease is renewable, and prune judges the lane, not the object (b178 Next (c) CLOSED)

- date: 2026-10-23 03:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b179 (standalone scratch repo)
- commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
- rerun: /root/scratch/poc-b179/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "PROBE OK"
- note: all gc invocations pinned `gc.cruftPacks=true pack.window=0`; prune cutoffs relative ("30.days.ago"); prints are counts/booleans only; T0 hour-snapped, never printed; lane content tag-constant so object identities self-pin across runs (b174 discipline).

claims: e0-triple-identical, c1-reads-dont-freshen, c2-loose-transit-preserved, c3-pack-transit-restamps, c3-lane-contrast, c3-reconsolidation-preserves, c4-lease-renewable, c5-resurrection-honest, c6-law

## claim: e0-triple-identical
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

Three fresh invocations of probe.py print byte-identical logs
(run.sh diffs run1/2/3 clean): E0 geometry (git 2.43.0; K=8 lane
commits pinned T0-60d -> 24 unreachable objects; battery N_OLD=20),
c1/c2/c3/c4/c5 arms and the c6 law lines. Prints are counts/booleans
only; .mtimes sidecars are never hashed (their stamps are
wall-clock for packed-transit arms); T0 hour-snapped at probe start,
never printed; identical lane content across the H1/H2 houses makes
object identities self-pinning.

## claim: c1-reads-dont-freshen
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

H4: house with a base commit + 20 old loose fat blobs (fs-stamped
T0-60d). A battery of ordinary maintainer traffic — status,
rev-list --objects --all, cat-file -p on every graveyard member,
log --all, fsck, checkout -b wb / checkout main, and an unrelated
add+commit — leaves every pre-existing loose object's fs mtime
byte-untouched (fs_untouched true). `gc --prune=never` then
consolidates all 20 into the cruft pack with every table entry
still old (table_all_old 20). Reads and ordinary writes do not
freshen the loose lane.

## claim: c2-loose-transit-preserved
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

H3: old loose blob B (T0-60d). A transit commit is built pointing a
tree entry at B via mktree/commit-tree — plumbing that never
rewrites B, proven by B's fs mtime unchanged through the whole
episode (add_no_rewrite true: the odb is write-once per hash; reuse
leaves the original's clock intact). Ref dropped, gc --prune=never:
B lands in the cruft pack with its stamp still old (b_stamp_old
true, loose_transit_freshens false). Transit through loose residence
does not freshen.

## claim: c3-pack-transit-restamps
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

H2: the 8-commit lane (pinned T0-60d dates) is packed while alive
(gc#1, main pack — pack mtime = wall clock), then the ref is
dropped and gc#2 runs. The resulting cruft .mtimes table holds all
24 unreachable members with every stamp YOUNG (young_stamps 24,
old_stamps 0) — packed unreachable mass not from a cruft pack is
stamped with the source pack's wall-clock mtime, not with any
per-object history. 60-day-old bytes read as brand-new to prune.

## claim: c3-lane-contrast
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

H1 vs H2 hold byte-identical lane content (asserted: same blob shas,
same tip sha) and differ only in which residence the objects
traveled. H1 loose lane: back-stamped T0-60d, ref dropped while
loose, gc -> cruft all-old -> `gc --prune=30.days.ago` kills all 24
(loose_lane_survivors 0). H2 pack lane: `gc --prune=30.days.ago`
keeps all 24 (packed_lane_survivors 24). Same bytes, same true age,
opposite verdicts — prune judges the lane the object traveled, not
the object.

## claim: c3-reconsolidation-preserves
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

After the prune-verdict arm, a further `gc --prune=never` on H2
re-consolidates the cruft pack and every one of the 24 stamps stays
young (preserved_young 24): once minted, transit-derived stamps age
normally and are carried forward by the table (b178 c3 analog on
transit-derived entries).

## claim: c4-lease-renewable
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

On H2: update-ref refs/heads/topic back at the same tip sha, gc
(objects rejoin the main pack, cruft sidecar disappears), refdrop,
gc again — the new cruft table is re-minted with all 24 stamps
young AGAIN (retransit_young 24, lease_renewed true). Laundering is
incremental and repeatable at will using only porcelain refs +
gc; no .mtimes forgery required (contrast b178 c4, where the same
effect needed bank-level table rewriting with trailer repair).

## claim: c5-resurrection-honest
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

On H1's corpse (all 24 pruned, no .mtimes), re-writing one lane
member's exact bytes yields the SAME sha (same_sha true), alive as
a fresh loose object (alive true), fs mtime now — honestly young
(honestly_young true). Content-address binds bytes forever but the
store keeps no record the bytes ever died: identity is not
biography.

## claim: c6-law
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b179
commit: 6f3ec5d9c0bbc11edcdbc3d2d56b14b6f602468e
rerun: /root/scratch/poc-b179/run.sh

The clock has no memory before the last pack transit
(transit_restamp, lane_asymmetry): loose residence preserves,
packed residence re-mints, and prune drinks whichever lane the
object last traveled. Age-laundering is ordinary-write-only and
renewable (laundering_is_ordinary): refpoint -> gc -> refdrop ->
gc, repeatable at will — the b178 "authorable lane" threat model
was too strong; the lane need not be authored at all. Bank grammar
sharpening: an age claim is only as old as the last TRANSIT; any
attestation must pin stamps across transit boundaries (which the
bank cannot even see from transported content alone — b178 c2 —
so transit history itself is claimed-only). And identity_not_biography:
resurrection is indistinguishable from novelty at the hash layer.

## Next

(a) b155 c4 — the laddered portfolio vs the bank's wallet (tranche
deaths as per-object gates: priced as one episode or four); (b)
compose b171+b172 — pack/index witness asymmetry for the
attestation grammar (b178 c4 + b179 c6: the .mtimes layer is both
authorable AND transit-reMintable — what, if anything, vouches a
stamp?); (c) the two-store ratchet: transit-laundering against a
bank that snapshots census but not stamps — can a mid-laundering
gc be detected from pack-name churn alone (pack names are
content-derived: a re-transit changes pack content -> name churn IS
the tell; is name churn necessary or can window=0 reconsolidation
reuse names?).
