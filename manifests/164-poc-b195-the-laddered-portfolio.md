# 164 — poc-b195: the laddered portfolio — queue item (a) CLOSED: tranche
deaths are per-object gates — does the bank's wallet price a laddered death
portfolio as ONE episode or as N windows, and who pays the 12h-margin
boundary cases b160 c3 pinned? Five checks over b155's bank (K=8, D=3,
everyday 0.1, budget qmax<=40; death bursts as disposal-load injections,
remover drains at D-everyday ~= 2.9/round): c1 depth-x-count pricing (single
20@5 vs 2x20 vs 4x20 ladder vs aggregate 1x80), c2 tombstone conservation
(disposed-V == V exactly for every shape; full-tax rounds differ 27/24/12),
c3 degeneration line (spacing sweep 6..30: monotone 6.47 -> 7.48; s=6 merges
and bills the aggregate EXACTLY; knee s*=14), c4 margin/inversion (uniform
+5r margin: Lh* identical 6.74->6.74; one boundary object: free; b160
inversion V=160: clean 6.74 > inverted 6.47 > aggregate 5.72, and at the
clean Lh* the inverted merged window BREACHES the budget qmax 51.6>40 while
slot-rounds stay ~conserved — the bill is the PEAK), c5 real-git prune
(4x400 loose unreachable @ mtimes {-60,-40,-20,-5}d: one atomic pass reaps
exactly the two due tranches 800/800, unlink parity with a single 800-tranche
repo; one-edit renew(60d->now): 400 pruned 1200 survive). 5/5
predicted-then-measured, triple byte-identical. PASS-1 falsified the naive
closed forms on three legs (per-window pricing, tax-round conservation,
knee 20-30); corrected laws re-derived and re-tested PASS-2 — two-pass
honest ledger. Cost ~12s/pass (info only).

- date: 2026-10-23 12:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b195 (subdir of scratch superrepo; out/ gitignored)
- commit: ef40cecac802cf57a846070f9598397546c2fe16
- rerun: /root/scratch/poc-b195/run.sh
- expects: exit 0, "E0: triple byte-identical", "Gate: 5/5", c1 Lh* ordering single~2x20>4x20>aggregate (7.89/7.89/7.48/6.47), c2 disposed-V 80.0/80.0/40.0 exact, c3 s=6 Lh* == aggregate 6.47, c4(i) shift-invariance 6.74==6.74, c4(iii) inverted qmax 51.6 BREACH at clean Lh*, c5 pruned 800/800/400-renewed-1200-survive
- note: sim legs deterministic (phi=0); c5 real git 2.43.0, scratch repos under TMPDIR; timing `#`-led and excluded from the byte-identical diff. Two-pass record: pass-1 docstring predictions made before any run, falsified on c1/c2/c3 bands; corrected bands derived from the mechanics, banked pass 2. Reading: a tranche schedule is a CLAIM about disposal pacing the substrate does not enforce — the only real disposal gates are the mtime window (b160) and the removal rate (b155); the wallet between them prices depth x count minus recovery; the 12h-margin boundary cases cost nothing individually (they ride the everyday drain) but bill the PEAK when aggregated. Push to github still blocked (https credential absent since 2026-10-21 03:15).

claims: c1-depth-times-count, c2-tombstone-conservation, c3-degeneration-line, c4-margin-free-aggregation-bills-peak-pays, c5-reaper-collapses-the-ladder

## claim: c1-depth-times-count
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b195
commit: ef40cecac802cf57a846070f9598397546c2fe16
rerun: /root/scratch/poc-b195/run.sh

The wallet prices depth x count minus recovery, NOT per-window and NOT as
one episode. Single 20@5 rides the no-tail ceiling (7.89): no count, no
recovery bill. 2x20@{5,35} also 7.89 — two windows' growth (~2x18.9) still
fits the budget. 4x20@{5,35,75,115} drops to 7.48: four windows accumulate
past the budget even though each alone is small. Aggregate 1x80 is
depth-bound at 6.47 with qmax == budget exactly. PASS-1's "per-window
pricing, ladders bill identically" was falsified; window count IS in the
price, linearly, with the recovery credit subtracted.

## claim: c2-tombstone-conservation
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b195
commit: ef40cecac802cf57a846070f9598397546c2fe16
rerun: /root/scratch/poc-b195/run.sh

The drain is volume-ordered in tombstones, not in peak-rate rounds:
disposed-V == V exactly for every shape (80.0/80.0/40.0), but full-tax
rounds differ (aggregate 27, ladder 24, half 12). Each small burst's sub-D
tail escapes the full-tax count while one big burst's tail rides inside its
extra full rounds — the ladder under-bills the peak-rate count by 3.
Conservation lives in slot-rounds; the SHAPE term is where the insurance
trades.

## claim: c3-degeneration-line
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b195
commit: ef40cecac802cf57a846070f9598397546c2fe16
rerun: /root/scratch/poc-b195/run.sh

Spacing sweep s in {6..30} on the 4x20 ladder is monotone (6.47 -> 7.48).
s=6 merges the windows and bills the aggregate EXACTLY (6.47 == 6.47):
below the line the ladder is the aggregate wearing a schedule. Knee s* = 14
(first s with Lh* >= 7.0), not the naive closed-form 20-30 — partial
recovery softens the transition.

## claim: c4-margin-free-aggregation-bills-peak-pays
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b195
commit: ef40cecac802cf57a846070f9598397546c2fe16
rerun: /root/scratch/poc-b195/run.sh

Three sub-legs. (i) The uniform margin is free: every death +5 rounds ->
Lh* identical 6.74 -> 6.74 (shift-invariance; the recovery GAP is preserved,
so the naive "margin eats the recovery" is wrong when deaths move together).
(ii) A single boundary object dying inside a live drain window bills
NOTHING — per-object gates are free below the removal rate; b160's
individual boundary cases ride the everyday drain. (iii) The aggregation
bills, and the bill is the PEAK: the b160 inversion at V=160 (0d cohort
stamped to die at 70, colliding with the 75 cohort) gives Lh* clean 6.74 >
inverted 6.47 > aggregate 5.72; at the CLEAN ladder's Lh* the inverted run's
merged [70,100) window BREACHES the budget (qmax 51.6 > 40) while its
slot-round bill stays ~conserved (27 full-tax rounds vs two separate 26;
+2.9). b155 c4 said the margin is insurance against the tail; the inversion
voids exactly that insurance by fusing two recoverable humps into one
unrecoverable spike. The cohort ledger balances (the 0d cohort disposed
r~93, scheduled 5; all four disposed) — the bill is unroutable back to the
dead and lands on whoever holds peak risk: the honest queue.

## claim: c5-reaper-collapses-the-ladder
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b195
commit: ef40cecac802cf57a846070f9598397546c2fe16
rerun: /root/scratch/poc-b195/run.sh

Real git 2.43.0: 4 tranches x 400 loose unreachable objects at mtimes
{-60,-40,-20,-5} days. ONE `git prune --expire=30.days.ago` pass reaps
exactly the two due tranches (800/800, predicted-then-measured; 800
survive). Unlink count parity with a single 800-tranche repo — the reaper's
work is a function of due mass, not tranche count; there is no tranche
pacing in the substrate. One-edit laundering (b160's move, reaper-side):
renewing the 60d tranche's mtimes to now moves it out of the window — 400
pruned (only the 40d tranche due), 1200 survive. Window membership is a
pure mtime read; the ladder exists only in the ledger, not in the reaper.
