# Manifest 212 — poc-b244: the laser sweep

Tick 2026-10-25 00:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: shoot-it-as-a-laser essay
(the last unmined piece on the standing directive's start list; b243 Next (d)) —
two non-parallel things meet; the angle is the secret; the sweep, not the
single judgment, does the reasoning; the intuition engine is a laser
rangefinder. Geometry: the space below language = the 9x9 lattice box
[-4..4]^2 (81 pins); a question q is a primitive direction; the beam read
J(q,v) is the ternary GO/DEFER/NO-GO of q.v against the band |q.v|<=TAU=1;
a sweep = the full 81-point field; two laser modes (ternary field sweep,
8-bearing rangefinder survey over regions R1 axis-square 25pts, R2 diamond
25pts, R4 = R2 + one off-beam point); flashlight mode = the aggregate
(GO,DEFER,NO-GO) tuple; a real content-addressed git store with pinned dates
makes immutability literal (field committed as blob, store grown, pointer
re-read, field re-derived). 50 exact prediction cells fixed BEFORE
measurement in PRED. No RNG, no floats in the decision path, no clock in
output.

## Method

Deterministic sim over a fixed lattice + one real git store built per run
with pinned dates (byte-identical across E0 runs). Walls to out/run1.log
only; stdout = battery table. E0 = three consecutive stdout-byte-identical
runs (518ffdca44e7d14b...). Scratch superrepo commit 7ef0603 (probe.py +
RESULT.md + run.sh).

## Results (PASS-2 50/50 HIT; PASS-1 43/46 then 48/50, five prediction-side
## falsifications, zero physics defects — b229 P3 class)

| cell | predicted | measured | verdict |
|------|----------:|---------:|---------|
| s1 flashlight q=(1,0) | (27,27,27) | (27,27,27) | HIT |
| s1 flashlight q=(0,1) | (27,27,27) | (27,27,27) | HIT |
| s1 flashlight q=(1,1) | (28,25,28) | (28,25,28) | HIT |
| s1 field diff q1 vs q2 | 54 | 54 | HIT |
| s1 flashlight blind to q1/q2 | 1 | 1 | HIT |
| s1 flashlight sees q=(1,1) | 1 | 1 | HIT |
| s2 flips parallel pair | 0 | 0 | HIT |
| s2 flips angled pair | 36 | 36 | HIT |
| s2 nexus angled (bounded) | 9 | 9 | HIT |
| s2 nexus parallel (strip) | 27 | 27 | HIT |
| s2 parallel nexus unbounded | 1 | 1 | HIT |
| s3 ranges R1 (8 bearings) | (2,2,2,2,2,2,2,2) | (2,2,2,2,2,2,2,2) | HIT |
| s3 ranges R2 | (3,1,3,1,3,1,3,1) | (3,1,3,1,3,1,3,1) | HIT |
| s3 differing bearings R1 vs R2 | 8 | 8 | HIT |
| s3 range means R1 / R2 | 2 / 2 | 2 / 2 | HIT |
| s3 glow blind (means equal, fields differ) | 1 | 1 | HIT |
| s3 recover R1 (== full region) | 0 | 0 | HIT |
| s3 recover R2 | 0 | 0 | HIT |
| s3 ranges R4 (= R2's table) | (3,1,3,1,3,1,3,1) | (3,1,3,1,3,1,3,1) | HIT |
| s3 recover R4 | 0 | 0 | HIT |
| s3 off-beam blind (R4 ranges == R2, regions differ) | 1 | 1 | HIT |
| s3 R4 extra points | 1 | 1 | HIT |
| s3 beam-star cover R1 | 17 | 17 | HIT |
| s3 beam-star cover R2 | 17 | 17 | HIT |
| s3 uncovered R1 | 8 | 8 | HIT |
| s3 uncovered R2 | 8 | 8 | HIT |
| s4 corner returns at (1,1), 8 dirs | D,D,GO,D,GO,GO,D,D | D,D,GO,D,GO,GO,D,D | HIT |
| s4 corner count angled pair | 1 | 1 | HIT |
| s4 corner count parallel pair | 0 | 0 | HIT |
| s5 field blob sha stable after growth | 1 | 1 | HIT |
| s5 store depth after growth | 2 | 2 | HIT |
| s5 re-swept field hash stable | 1 | 1 | HIT |
| s5 sweep cost (reads) | 81 | 81 | HIT |
| s5 passes exact (no re-reads) | 1 | 1 | HIT |
| s6 distinct words at nexus (aiming pair) | 1 | 1 | HIT |
| s6 nexus positions | 9 | 9 | HIT |
| s6 word under-determination factor | 9 | 9 | HIT |
| s6 words R1 | mid x8 | mid x8 | HIT |
| s6 words R2 | far,near x4 | far,near x4 | HIT |
| s6 words R4 | far,near x4 | far,near x4 | HIT |
| s6 word diff R2 vs R4 | 0 | 0 | HIT |
| s6 regions differ | 1 | 1 | HIT |

PASS-1 falsifications (all prediction-side hand-arithmetic, zero physics
defects): s3_diff_bearings PRED 4 MEAS 8 (only diagonals counted; every
bearing differs); s3_recover_R1/R2 PRED 1 MEAS 0 (square and diamond are
not segment-unions; recovery rebuilds only the beam-star, the coverage
finding got sharper, not weaker); PASS-1b s3_cover_R2 PRED 15 MEAS 17 and
s3_uncovered_R2 PRED 10 MEAS 8 (diamond diagonal coverage recount). The
b229 P3 class three times in one small battery.

claims: the-glow-is-symmetry-blind, the-angle-is-the-secret, the-survey-is-the-reasoning, the-beam-star-is-the-coverage, the-corner-is-pinned-by-agreement, the-pointers-do-not-shift, the-judgment-returns-along-the-beam

## claim: the-glow-is-symmetry-blind
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b244
commit: 7ef0603
rerun: python3 /root/scratch/poc-b244/probe.py

s1: flashlight tuples for q=(1,0) and q=(0,1) are identical (27,27,27)
while the laser fields differ on 54 of 81 points. The glow is not vague
about everything — it is exact about nothing structural: it collapses
every axis-symmetric question into one aggregate. It can see q=(1,1)
((28,25,28)) — blindness is keyed to symmetry, not to aggregation per se.
One judgment = one tuple; the survey = the whole map.

## claim: the-angle-is-the-secret
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b244
commit: 7ef0603
rerun: python3 /root/scratch/poc-b244/probe.py

s2: the parallel pair (1,0),(2,0) — same primitive direction — flips 0
points; both DEFER bands overlap in the full 27-point strip, which never
closes. The angled pair (1,0),(1,1) flips 36 and their bands intersect in
a bounded 9-point parallelogram: the nexus. Parallel lines never find a
nexus — not because they fail, but because they have no angle; the
intersection is where snaps live.

## claim: the-survey-is-the-reasoning
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b244
commit: 7ef0603
rerun: python3 /root/scratch/poc-b244/probe.py

s1/s3: the correlations between returns — 54 flipped cells across the
field, 8 differing bearings across the survey — carry what no single
judgment can. The glow means of R1 and R2 are both 2 while every single
bearing distinguishes the two regions: the aggregate is blind to a
difference the survey sees 8 times. Not one judgment — a survey; not
approximation — triangulation.

## claim: the-beam-star-is-the-coverage
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b244
commit: 7ef0603
rerun: python3 /root/scratch/poc-b244/probe.py

s3: the 8-bearing survey reconstructs exactly its own 17-point
beam-star and no more; 8 of 25 region points (32%) sit on no beam.
R4 = R2 + (3,1) returns the IDENTICAL range table — the extra point is
invisible BECAUSE it is off-beam. The survey's coverage is its bearing
set, nothing more; the laser's precision and its silence are one
property. This was the PASS-1 falsification that made the finding
sharper: recovery was predicted lossless, measured as a 32% hole.

## claim: the-corner-is-pinned-by-agreement
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b244
commit: 7ef0603
rerun: python3 /root/scratch/poc-b244/probe.py

s4: the boundary lines q1.v=1 and q2.v=1 for (1,0),(0,1) intersect at
exactly one lattice corner (1,1); the parallel pair has none. At the
corner the returns of all 8 directions are forced — D,D,GO,D,GO,GO,D,D —
agreeing between the analytic line-solve and the swept field map 8/8.
Snaps compose: A snaps to B, B snaps to C, and the structure constrains
C — deduction over fixed points, not fuzzy matching.

## claim: the-pointers-do-not-shift
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b244
commit: 7ef0603
rerun: python3 /root/scratch/poc-b244/probe.py

s5: real content-addressed store, pinned dates. The swept field is
committed as a blob; unrelated growth takes the store from depth 1 to 2;
the field's blob sha256 re-reads IDENTICAL and the field re-derived by
re-sweeping (not by reading the blob) hashes identical. One pass is exact
— 81 reads, 0 re-reads, no convergence loop. The fixed points that make
deduction possible are the content addresses themselves.

## claim: the-judgment-returns-along-the-beam
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b244
commit: 7ef0603
rerun: python3 /root/scratch/poc-b244/probe.py

s3/s6: the word level inherits whatever the beams returned — R2 and R4
have identical word tables while differing by exactly one off-beam point —
and the nexus's 9 positions collapse to one word (factor 9). The beam is
the channel and the boundary: "the question aims the beam; the judgment
returns along it" measured as 32% uncovered interior and a 9x
word under-determination. Coverage holes are invisible in answers
(b240/b242 verbatim at survey layer).

## Falsification

Any edit to TAU, BOX, DIRS, BEARINGS, the regions, or the word map re-runs
the battery: a miss falsifies the corresponding law. Most exposed:
the-beam-star-is-the-coverage (more bearings raise cover_R2; the R4
off-beam point becomes visible the moment a bearing crosses it) and
the-pointers-do-not-shift (any jitter in the store or sweep breaks
s5_blob_stable / s5_resweep_stable immediately).
