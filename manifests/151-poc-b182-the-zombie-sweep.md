# 151 — poc-b182: the zombie sweep — a mixed graveyard under repeated no-op laundering cycles: riders re-lease forever, parked corpses keep frozen biographies, and the age reaper takes exactly the honest-old — after one pass the zombie cohort is all-young and no age policy ever fires again (b181 Next (c) CLOSED)

- date: 2026-10-23 05:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b182 (standalone scratch repo)
- commit: c5322b5e0484842cb13f17754e28d20702e384ca
- rerun: /root/scratch/poc-b182/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "PROBE OK"
- note: all gc invocations pinned `gc.cruftPacks=true pack.window=0 --prune=never` except the teeth arms (`--prune=30.days.ago` / `--prune=now`); prints are counts/booleans only; stamps pinned to distinct hour-snapped epochs T0-3600..T0-18000 and T0-60d (never printed as values); lane content tag-constant ("zom") so object identities self-pin across runs and houses (b174/b179/b181 discipline).

claims: e0-geometry, c1-sweep-freezes-corpses, c2-midedit-fresh-corpses, c3-reapers-inversion, c4-zombie-immortality, c5-final-reaper, c6-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b182
commit: c5322b5e0484842cb13f17754e28d20702e384ca
rerun: /root/scratch/poc-b182/run.sh

git 2.43.0; K=8 lane commits pinned T0-60d -> 24 members. Drop
topic, pin lane loose mtimes OLD, gc window=0 -> C1 (loose-fed,
all 24 stamps == OLD). n=2 tail rebase (b181 machinery) rewrites
the last two lane commits: 6 new objects, 6 dead {2 commits, 2
trees, 2 sole-referenced blobs}. Alive stage: lone cruft pack of
exactly the 6 corpses, stamps PRESERVED == OLD (b181 c5 rule,
re-confirmed on this house). Rest @ PM (T0-3600): one 30-member
cruft pack — 24 riders == PM exactly, 6 corpses == OLD exactly.
Triple-run harness diffs run1/2/3 clean.

## claim: c1-sweep-freezes-corpses
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b182
commit: c5322b5e0484842cb13f17754e28d20702e384ca
rerun: /root/scratch/poc-b182/run.sh

Two no-edit ratchet cycles (@ PM2, @ PM3) over the mixed
30-member graveyard. Riders: re-leased to each pin EXACTLY (24/24
at PM2, 24/24 at PM3) by proxy through the alive pack (b181 c2
rule generalizes to a mixed cohort). Corpses: stamps frozen ==
OLD through BOTH the alive stage (parked, never transit M') and
every rest (6/6 at each of 4 observation points). Census constant
30. Pack NAME stable across the whole sweep (constant members;
b180 silence holds with corpses riding in the pack — the .mtimes
bytes churn inside the constant name). So under no-op cycling the
two cohorts' age claims diverge without bound: riders claim
hours, corpses claim their true biography.

## claim: c2-midedit-fresh-corpses
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b182
commit: c5322b5e0484842cb13f17754e28d20702e384ca
rerun: /root/scratch/poc-b182/run.sh

Mid-sweep n=1 tail rebase at the current tip kills {C7', T7',
B7'} — objects that were RIDERS stamped @ PM3 (young). First mint
of FRESH corpses with young stamps. Alive-stage lone cruft: 9
corpses — 6 OLD-exact (frozen through the explode, third
confirmation of b181 c5) + 3 PM3-exact (fresh corpses enter the
graveyard carrying the stamp they died with). Rest @ PM4: census
33 = 24 riders @ PM4 + 6 old @ OLD + 3 fresh @ PM3. Pack name
churns (membership change = the tell, b181 c2). New measured
fact: corpse entry stamps = the object's stamp at kill time,
carried pack-to-pack from the .mtimes table — a corpse's claimed
age starts honest and stays frozen.

## claim: c3-reapers-inversion
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b182
commit: c5322b5e0484842cb13f17754e28d20702e384ca
rerun: /root/scratch/poc-b182/run.sh

gc --prune=30.days.ago on the 33-member house: deaths = EXACTLY
the 6 old corpses (60d, honest stamps < cutoff). Survivors 27 =
24 riders (@ PM4) + 3 fresh corpses (@ PM3) — every survivor's
claim is young. Stamps exact-CARRIED across the prune repack
(riders 24 @ PM4, fresh 3 @ PM3 — expiry is subtractive only; it
never re-mints what it spares, a new load-bearing rule for the
bank model). Pack name churns (membership 33->27; the tell and
the reaper coincide). fsck --unreachable census 27, rc 0. THE
REAPER'S INVERSION: the age reaper's cut is perfectly correlated
with stamp honesty, not with true residence — the riders are
truly 60d old and survive; the old corpses are the same age and
die; the fresh corpses survive because their claims are true.
Honesty is the only fatal condition in the graveyard.

## claim: c4-zombie-immortality
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b182
commit: c5322b5e0484842cb13f17754e28d20702e384ca
rerun: /root/scratch/poc-b182/run.sh

Post-prune cycle @ PM5: riders 24 re-leased exactly; fresh
corpses 3 frozen @ PM3 through another alive-stage transit
(second young-corpse freeze test — young corpses behave
identically to old ones: stamps frozen, only riders drink the
lease). Census 27, pack name stable. Then a SECOND age-prune
(--prune=30.days.again): predicted and measured NO-OP — census
27, stamps exact (24 @ PM5, 3 @ PM3), pack name stable, every
claim young. THE ZOMBIE COHORT: after surviving the first reaper
visit, the graveyard is all-young forever — no age-based policy
will ever fire again, no matter how many more cycles or prunes
pass. The launderer only has to survive the first visit; the
honest never survive any.

## claim: c5-final-reaper
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b182
commit: c5322b5e0484842cb13f17754e28d20702e384ca
rerun: /root/scratch/poc-b182/run.sh

gc --prune=now: all 27 unreachable members expire immediately —
cruft pack absent (no .mtimes sidecar), fsck --unreachable empty,
exit 0. The policy-free reaper is the ONLY reaper the zombie
cohort cannot fool: age-based expiry is claim-driven and the
claims are laundered; prune=now ignores claims entirely. Any
liveness policy that trusts stamps is already defeated by one
survived laundering cycle.

## claim: c6-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b182
commit: c5322b5e0484842cb13f17754e28d20702e384ca
rerun: /root/scratch/poc-b182/run.sh

Bank's timeline: census 30 -> 30 -> 30 -> 33 -> 27 -> 27 -> 27 ->
0 across {E0 rest, sweep x2, mid-edit rest, prune A, post-prune
cycle, second prune, final reaper}. Churn events = exactly the
three membership changes {mid-edit, prune A, final reaper}; every
silent laundering rest leaves name AND census untouched. The
bank watches the executions (prune churn) and the absolutions
(survivor stamps carried), never the laundering that decided
them — and its only durable census signal after the first reaper
visit is a permanently all-young graveyard, i.e. the ABSENCE of
future age signal. Laws: the_reapers_inversion (age prune selects
on honesty) / the_zombie_cohort (first-visit survival = permanent
immunity under age policy) / corpses_keep_biography (corpse stamps
are the only trustworthy ages; frozen through alive stage, rest,
prune repack, and cycle) / the_tell_and_the_reaper_coincide
(name churn <=> membership change, at the edit and at every
reaping, never at laundering) / the_prune_carries (expiry is
subtractive; survivors' stamps carry exactly from .mtimes).

## Next

(a) b155 c4 — the laddered portfolio vs the bank's wallet (tranche
deaths as per-object gates: priced as one episode or four); (b)
compose b171+b172 witness asymmetry — what vouches a stamp, now
that c3 banked that prune carries stamps subtractively (the
.mtimes table is the sole age authority and it is authorable,
b178); (c) cross-house tell — can a bank distinguish the zombie
cohort's all-young graveyard from a genuinely young house at all
(b181 c1 feed-path confound says bytes differ cross-feed; is
there any census-resident residue)?
