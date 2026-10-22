# 152 — poc-b183: the cross-house tell — three houses (genuine young, naive laundering, forgery laundering), two bank vantages and a wallet: the census cannot vouch for itself (G and Z are structure-identical while 24/24 stamps lie), content access breaks the tie, date forgery narrows the tell to an age-immortal corpse cohort, and the only universal tell is extrinsic — the wallet's pin→stamp memory (b182 Next (c) CLOSED)

- date: 2026-10-23 05:50 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b183 (standalone scratch repo)
- commit: c55e95b8ed914886846a987599d442cffa1c7022
- rerun: /root/scratch/poc-b183/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "PROBE OK"
- note: stamps absolute, hour-snapped, distinct, never printed; prints are counts/booleans only; content tag-constant per house ("g"/"z"/"f") so pins self-pin across runs; all gc invocations pinned `gc.cruftPacks=true pack.window=0 --prune=never` except the teeth arms (`--prune=30.days.ago` / `--prune=now`); git 2.43.0.

claims: e0-geometry, c1-confound, c2-content-vantage, c3-structure, c4-forgery, c5-wallet, c6-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b183
commit: c55e95b8ed914886846a987599d442cffa1c7022
rerun: /root/scratch/poc-b183/run.sh

Three houses on the identical lane geometry (K=8 commits, 24
members): G genuine-young (committer dates young, loose mtimes
pinned young, one fold); Z naive-launderer (dates 60d old, loose
mtimes OLD, one no-op cycle re-leasing all 24 pins to young per
b181 c2); F forgery-launderer (Z, then all 8 commits rewritten
with young committer dates via commit-tree over the same
trees/parents; old commits are already corpses; the 8 forged
commits fold in as loose-pinned young). G also runs an HONEST
full cycle (lease mechanism exercised with the same pin) as the
false-positive arm. Triple-run harness diffs run1/2/3 clean.

## claim: c1-confound
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b183
commit: c55e95b8ed914886846a987599d442cffa1c7022
rerun: /root/scratch/poc-b183/run.sh

Cross-house member sha sets are fully disjoint (tag-constant
content differs by construction; re-confirms b181 c1's feed-path
confound at house scale) and total pack bytes differ — the bank
has no sha anchor across houses, so any comparison must be
structural. Both G and Z churn the pack name C1→rest with
membership constant (fold-path effect; see c6.law05).

## claim: c2-content-vantage
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b183
commit: c55e95b8ed914886846a987599d442cffa1c7022
rerun: /root/scratch/poc-b183/run.sh

V1 = bank reads object content (commit headers). Gap profile =
stamps vs committer epochs, bucketed old (committer >30d older
than the young stamps). G: gap_old 0, gap_young 8, nodate 16.
Z: gap_old 8, gap_young 0, nodate 16 — a perfect 8/8 separation
on commits alone. TELL EXISTS at content vantage. Trees/blobs
carry no internal dates (nodate) — the tell lives only in commit
objects; a commit-free graveyard would be invisible even here.

## claim: c3-structure
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b183
commit: c55e95b8ed914886846a987599d442cffa1c7022
rerun: /root/scratch/poc-b183/run.sh

V2 = bank sees pack headers + idx + .mtimes only. G vs Z
signatures: members 24/24, packs 1/1, stamp epochs 1/1, type
mix equal (8 commit/8 tree/8 blob), size ladder equal (all
blobs 2000B; tree/commit sizes length-matched by construction).
structure_tell FALSE — every census-resident observable matches
while 24/24 stamps lie. The histogram cannot see the laundering.

## claim: c4-forgery
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b183
commit: c55e95b8ed914886846a987599d442cffa1c7022
rerun: /root/scratch/poc-b183/run.sh

F (date forgery): census 32 (16 carried pins + 8 corpses + 8
forged commits), single young epoch (uniform pin), gap profile
8 old / 8 young / 16 nodate — the V1 tell narrows to the corpse
cohort (8/32) and CANNOT close: forging a date kills the old
commit, and corpses keep biography (b181/b182). The 30d reaper
pass over F is a NO-OP (census 32, stamps exact, name stable,
fsck 32) — the corpse stamps honestly claim young, so the
reaper's inversion (b182 c3) makes the tell age-immortal.
prune=now takes all 32: the only perfect eraser executes the
whole graveyard.

## claim: c5-wallet
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b183
commit: c55e95b8ed914886846a987599d442cffa1c7022
rerun: /root/scratch/poc-b183/run.sh

V3 = bank wallet, extrinsic: pin → stamps observed across
visits. G honest cycle: 0 mutations (the lease mechanism itself
fired — re-lease to the SAME stamp is observationally silent).
Z: 24/24 pins mutate OLD→young on the first cycle. F: 24
mutations at fold (16 carried + 8 corpses); after prune=now the
house is perfectly clean and the wallet still remembers (32
pins observed, 24 with mutation history). No honest path
mutates; every laundering mutates. The residue is never in the
house.

## claim: c6-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b183
commit: c55e95b8ed914886846a987599d442cffa1c7022
rerun: /root/scratch/poc-b183/run.sh

the_census_cannot_vouch_for_itself / the_nexus_remembers
(the universal tell is extrinsic; hash-as-correlation-point) /
the_forgery_narrows_but_cannot_close (age-immortal corpse
cohort) / the_eraser_takes_all / the_name_fingerprints_the_fold_path
(honest G churns its pack name C1→rest with membership constant —
b180's churn tell is calibrated only among same-fold-path folds;
against C1 it false-positives on honest houses). Design
correction banked: pack name is a function of fold path + member
order, not of membership alone — the house's own metadata is
noisy even when honest; only the wallet is a clean channel.

## Next

(a) b155 c4 — the laddered portfolio vs the bank's wallet
(tranche deaths as per-object gates); (b) compose b171+b172
witness asymmetry — what vouches a stamp, now that c5 banked
that the wallet's pin→stamp history is the only clean channel;
(c) wallet formalization — stamp-mutation as the laundering
signature across a bank's multi-house portfolio, including the
false-positive arms: can ANY honest maintenance path (repack,
cruft explode, refill, branch surgery) mutate a resident pin's
stamp? b183 tested the no-op-cycle arm only.
