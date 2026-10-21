# Manifest 126 — poc-b157: the janitor's count — R-stability bought blind (two-fire sweeps, dose-paced scheduling, ledger-blind filing)

Tick 2026-10-21 23:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 19 — b155's Next leg (b): the
janitor's COUNT. gc --auto samples one fanout bucket (125's parent
leg); maintenance.loose-objects counts ALL loose objects (threshold
100). Can a grammatical count make the sweep trigger R-stable — and
what does switching janitors cost? All-real-git PoC (git 2.43.0), no
simulation leg: 24 salted scratch repos plus dose-paced and
composition houses. Two pre-flight empirics shape the rig: E1 the
loose-objects task is a TWO-FIRE sequence per pile (fire 1 packs all
loose incl. unreachable and leaves the loose copies — count and
prune-packable both read the full pile; fire 2, gated on the same
still-visible pile, writes no new pack and removes the copies; fire
3+ no-op); E2 gc's prune advisory is sweep-gated, not state-gated
(pruneExpire=never prints only when the sampler's trigger fires).
Deterministic (salted content pins fanout; git dates pinned),
idempotent (triple run byte-identical with wall-clock masked). Env of
record: bash 5.2, git 2.43.0, python 3.12, x86_64.

Headline: the exact count exists, is grammatical, is public, and
fires deterministically — the R-stability question answers yes. What
breaks is everything around the trigger. c1: 24 salted repos at
N=2000 loose; bucket-17 occupancy min 3 max 16 sd 2.52 (binomial
model 2.79); the sampler at gc.auto=2048 fires on a 4/24 salt-luck
subset while the count trigger (threshold 1999) packs+clears 24/24.
c2: the count trigger is dose-paced and its pause bill is conserved —
5 clusters of 101 at threshold 100 make exactly 5 pile-packs (one per
pile, each pile permanently filed as its own pack) with the pile
duplicated after fire 1 ([103,101,101,101,101]); packing 5000 objects
costs ~4-5x packing 1000, so lowering the threshold never reduces the
pause work, it only moves the schedule onto the dose's clock. c3: the
janitor's own ledger is blind to its own sweep — after fire 1 on
302 loose (300 unreachable + commit + tree) the ledger reads the FULL
pile (count 302, prune-packable 302); after fire 2 it reads 0 while
fsck still counts all 300, now packed; total population unchanged at
every step; only repack -ad + prune --expire=now removes the mass
(300 -> 0, total -> 2) — removal exists in the grammar and nowhere on
the janitor's plate: the janitor FILES the garbage, it does not remove
it. c4: the sampler's noise is noise only relative to true N — and
true N is published (count-objects); across 24 repos both janitors'
firing is predictable from public state with 100% accuracy
(readdir(objects/17) vs ceil(gc.auto/256); count-objects vs
threshold); the janitor is the only party consuming its own sample.
c5: composition — one dose (2000 + 6x80 unreachable), three houses,
identical total population 2482 everywhere. No janitor: loose 2482,
all visible. Sampler only (125's house): reachable work packed, pile
visible (loose 2480), prune advisory rings on each sweep. Both: each
dose filed into its own pile-pack (8 packs), loose reads 0 from the
first clear onward, unreachable 2480 still present, the armed sampler
never fires and the advisory never rings (6/6 silent) — the count
janitor keeps the loose store empty, which keeps bucket 17 empty,
which keeps the sampler's trigger dead, which keeps the advisory
quiet. Each janitor's cleanliness silences the other's alarm.

## claim: the-count-is-exact-and-it-is-public
says: The R-stability b155 asked about is achievable: the exact count
exists and is grammatical (maintenance.loose-objects, threshold
configurable). On 24 salted repos at a fixed N=2000 loose, the
sampler's trigger state (bucket-17 occupancy) spans min 3 max 16, sd
2.52 against the binomial model 2.79 — and at one fixed gc.auto=2048
(fires iff count(17)>8) the sampler fires on a 4/24 salt-luck subset
of identical houses. The count trigger at threshold 1999 packs and
clears 24/24. Stability is not the hard part.
repo: poc-b157
commit: 2120ef1
rerun: python3 probe.py  # c1 PASS: spread 3-16 sd 2.52 (model 2.79); sampler 4/24, count 24/24
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-trigger-is-dose-paced-and-the-pause-bill-is-conserved
says: The count trigger is self-resetting (the clear drops the ledger
to zero, so the next fire is always exactly threshold writes away),
which makes the dose the pace-setter: 5 clusters of 101 loose at
threshold 100 produce exactly 5 sweeps, each one pile after the
previous, and each pile becomes its own PERMANENT pack (5 pile-packs;
loose after fire 1 reads [103,101,101,101,101] — the pile, duplicated,
pack + loose copy). The pause bill is conservation, not reduction:
packing 5000 objects wall-times ~4-5x packing 1000 (4.06/4.70/4.80
across runs) — lowering the threshold never reduces the total packing
work; it only moves the sweep schedule onto the dose's clock.
Precision about time is worth more to the dose than to the bank.
repo: poc-b157
commit: 2120ef1
rerun: python3 probe.py  # c2 PASS: 5/5 pile-packs, copies [103,101,101,101,101], ratio ~4-5x
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-janitors-ledger-is-blind-to-its-own-sweep
says: The loose-objects task is a two-fire sequence per pile, and the
first fire is invisible to the gate that fired it: fire 1 packs ALL
loose objects (reachable and unreachable alike) into a new pack and
leaves the loose copies — count-objects reads the FULL pile
(302, prune-packable 302) after the sweep, so the gate re-fires on
the pile it just packed; fire 2 writes no new pack and removes the
copies (count 0). The total object population never changes at any
step (302 -> 302 -> 302) while fsck --unreachable counts all 300 at
every step, ending packed. Only the explicit act outside the task's
plate — repack -ad + prune --expire=now — removes the mass (300 -> 0,
total -> 2). The janitor FILES the garbage; it does not remove it.
This is the third instance of the substrate under-loading its own
janitor, after the one-bucket sampler (125) and the deferred prune.
repo: poc-b157
commit: 2120ef1
rerun: python3 probe.py  # c3 PASS: fire1 302/302-pp, fire2 0, fsck 300 throughout, prune leg 300->0
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-only-blind-party-is-the-janitor
says: The sampler's noise is noise only RELATIVE TO TRUE N — and true
N is published by the substrate itself (count-objects -v), while the
janitor's own sample is a public directory (objects/17). Across the
same 24 salted repos, firing of both janitors is predictable from
public state with 100% accuracy: sampler via readdir(objects/17) vs
ceil(gc.auto/256) (24/24), count via count-objects vs threshold
(24/24). Nobody needs the estimate; the sampler subtracts information
that everyone else can re-add, and the only actor consuming its own
sample is the janitor itself.
repo: poc-b157
commit: 2120ef1
rerun: python3 probe.py  # c4 PASS: 24/24 both janitors
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-two-janitors-cooperate-to-hide-the-mass
says: One dose (2000 + 6x80 unreachable), three houses, identical
total population (2482) everywhere; they differ only in what the
ledgers say. No janitor: loose 2482, all visible. Sampler only
(b155's house): reachable work packed, pile visible (loose 2480), and
the prune advisory — sweep-gated, not state-gated (E2) — rings on
every sweep. Both: the count janitor files each dose into its own
pile-pack (8 packs); the loose store reads 0 from the first clear
onward; unreachable 2480 still present; the armed sampler (gc.auto
2048, would fire at b17>8) never fires because bucket 17 is empty,
and the advisory never rings (6/6 silent rounds). The count janitor
keeps the loose store empty, which keeps bucket 17 empty, which keeps
the sampler's trigger dead, which keeps the advisory quiet: each
janitor's cleanliness silences the other's alarm, and the house reads
cleanest on every ledger the grammar offers precisely when its garbage
mass is largest.
repo: poc-b157
commit: 2120ef1
rerun: python3 probe.py  # c5 PASS: 2482 identical totals; (iii) loose 0 x6, unreach 2480, silent 6/6
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

Artifacts: /root/scratch/poc-b157/{probe.py,README.md,triple-run.sh};
repo commit 2120ef1 (pinned 2026-10-21T23:45:00+08:00). probe.py sha256
17a2386252b516b36b4532a356b89a44495ddd9c827adae5e472149767a7a131;
README.md sha256
2b8a1035de1389958347097e1430744cb463d779a0c7a37d280bb8ea96f38126;
triple-run.sh sha256
3e7794e6318e26a617a4319f9a387971805de61f1cb31ce5c9589d2f2678792b.
Gate: 5/5, three consecutive byte-identical runs (wall-clock masked).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
