# 142 — poc-b173: the clock's two verdicts — 2-second mtime swap flips the graveyard in the same path; midx not the carrier (b169 Next (b) CLOSED)

- date: 2026-10-22 22:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b173 (standalone scratch repo)
- commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
- rerun: /root/scratch/poc-b173/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "E0.done"
claims: e0-same-path-determinism, c1-two-second-swap-flips-graveyard, c1x-shipped-schedule-pardons, c2a-not-midx-content, c2b-not-midx-existence, c2c-tie-collapses-to-lex, c4-scale-and-margins

## claim: e0-same-path-determinism
repo: /root/scratch/poc-b173
commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
rerun: /root/scratch/poc-b173/run.sh

Three fresh invocations of the probe print byte-identical logs
(run.sh diffs run1/2/3 clean). The print set is pack basenames,
counts, and sizes only — no wall clock, pids, or tmp paths — and
the house content is fully pinned (commit dates fixed; fat cohorts
content-derived; margins >= 5KB slack vs zlib noise). Same-path,
same-bytes reruns are deterministic: the graveyard flip shown in c1
is attributable to the stamp swap, not to run-to-run ambient noise.

## claim: c1-two-second-swap-flips-graveyard
repo: /root/scratch/poc-b173
commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
rerun: /root/scratch/poc-b173/run.sh

House: 10 hand-minted packs — main tip pack, six F filler cohorts
(36 objects, T-61d), pivotal X (300 objects) and Y (290 objects)
both stamped 60d old and inside gc's 2-week window (survive ONLY if
laundered young), and young L (315 objects, T-60s, anchor). batch =
bytes(second-largest X)+1 = 603933 (L anchored out). Arm A: X is 2s
OLDER than Y -> the fill's mtime-asc walk (b165/b167) admits X as
pivotal1 and rejects Y at the cap (running 676800 >= batch);
fold = {main, F1..6, X} = 339 objects; bare-verb completion expires
the 8 sources; gc cruft = 651 (F+X+L); X SURVIVES. Arm B: the SAME
2.0s difference swapped (Y older) -> identical batch, identical
pack bytes, identical midx (c2a) -> fold launders Y; cruft = 641;
X DIES. Graveyard diff = exactly N_X - N_Y = 10. Both verdicts are
reachable in the same path across identical reruns, differing only
in two seconds of pack-mtime jitter. The completion half runs as the
BARE VERB `multi-pack-index expire` (b172 c4b: byte-identical to the
janitor's own expire half) because a second full fill at this
geometry re-fires and refolds {leftover, L} — the pardon, measured
in c1x.

## claim: c1x-shipped-schedule-pardons
repo: /root/scratch/poc-b173
commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
rerun: /root/scratch/poc-b173/run.sh

Shipped-schedule control (arm A stamps, TWO full fills, then gc):
the second fill re-fires at the 3-pack geometry (batch = second+1
admits the second-largest and every smaller uncovered pack, >=2
candidates), refolds {leftover-Y, L} into a young product, and gc's
cruft then carries the FULL cohort: cruft_n = 941 = total unreachable
(36+300+290+315), vs 651 under the bare-verb completion. The
continuous shipped schedule does not just launder the fill's chosen
pivotal — at cap margin its refold pardons the leftover too, erasing
the walk's asymmetry entirely. Consequence banked: under the shipped
schedule, mtime-jitter between same-age cohorts is load-bearing ONLY
during the window before the second fill arrives; the schedule's
steady state converges to universal pardon at cap-margin
geometries, while the death sentence it commutes elsewhere
(b169) is set by exactly this walk.

## claim: c2a-not-midx-content
repo: /root/scratch/poc-b173
commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
rerun: /root/scratch/poc-b173/run.sh

The midx written before the swap arms run is byte-identical (sha256
99f80768.. in this build's run; recomputed per run and asserted
equal) in arm A and arm B, yet the verdicts differ (651 vs 641;
X survives vs dies). The midx carries no time chunk (b170 c1 item 4)
and PNAM is content-pinned lex (b167): the two arms differ ONLY in
pack mtimes, which the midx does not record. The carrier of the
verdict difference is therefore the mtime lattice as read by the
fill's walk — not the index layer.

## claim: c2b-not-midx-existence
repo: /root/scratch/poc-b173
commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
rerun: /root/scratch/poc-b173/run.sh

Deleting the midx before gc does not change either arm's verdict:
arm B without midx -> cruft 641, X dies; arm A without midx ->
cruft 651, X survives — byte-equal to the with-midx arms. The gc
cruft repack rebuilds whatever index it needs; the verdict was fixed
at fill time and frozen into the fold product's mtime and the
cruft bill. The midx is neither content-carrier (c2a) nor
existence-carrier (c2b) of the graveyard difference.

## claim: c2c-tie-collapses-to-lex
repo: /root/scratch/poc-b173
commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
rerun: /root/scratch/poc-b173/run.sh

With X and Y stamped at the SAME second, the mtime tie collapses to
the lexicographic pack-name tiebreak (b167) and the fold picks one
pivotal deterministically (tie arm: cruft 641, fold fixed across
repeated runs, fold pack name identical across reruns). The
graveyard stops flipping: same-second jitter-free stamps give a
single verdict. This is the positive control that the flip in c1 is
specifically the 2-second ordering, not ambient tie noise — and it
reproduces b167's tiebreak at conveyor-relevant pack counts (10
packs). Banked implication for b169's regime: at natural
distinct-second timestamps the mtime lattice fully orders the walk;
flips across fresh directories (b169's 5/6 vs 1/6) arise only where
enumeration order leaks at cap-margin ties — the two regimes are
complementary, not contradictory.

## claim: c4-scale-and-margins
repo: /root/scratch/poc-b173
commit: 55dab1670c402c0a7141abefd44aa5e4c745efcd
rerun: /root/scratch/poc-b173/run.sh

Scale and margin discipline: 10 packs, 941 unreachable objects; L - X
= 30195B and X - Y = 20130B, both >= 5120B slack vs zlib noise (the
b155/b167 lesson: never compare near-tied byte sizes); walk margin
fold_running - batch = 72867B < Y's 583802B, so the cap rejects the
second pivotal under EVERY walk order that respects the lattice; the
F tier (72KB over 7 packs) is admitted entirely at exact mtime ties
within the T-61d second-tier, exercising the tiebreak at
conveyor-relevant pack counts. All gates asserted, triple-run
byte-identical.
