# 138 — poc-b169: the janitor commutes death sentences — the fill's fold rejuvenates honest-old mass; gc pardons exactly what R2 touched

- date: 2026-10-22 14:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b169 (own git repo)
- commit: 2558f8fbc9b29636767f79d612708a23d8eefe02
- rerun: /root/scratch/poc-b169/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS (E0=True c1=True ctl=True c2=True c3=True c4=True)"
claims: e0-fold-rejuvenates-mechanism, c1-commute-survives-control-dies, c2-survival-is-r2-selection, c3-cruft-bill-young-after-fold, c4-stay-length-is-last-fold-bill-frozen, enumeration-order-flips-shared-house-verdict

## claim: e0-fold-rejuvenates-mechanism
repo: /root/scratch/poc-b169
commit: 2558f8fbc9b29636767f79d612708a23d8eefe02
rerun: /root/scratch/poc-b169/run.sh

100% of a 60-day-old pack's unreachable objects (200 fat blobs,
cohort tag b169-O, pack utime'd to 60d) are carried into an
incremental-repack fold product whose pack mtime is the fill's wall
clock (measured fresh: <300s). The mass's only age signal — regular
packs have no per-object timestamps — resets to zero by the act of
being folded. No writes to .git by anything but `git maintenance`
(explicit --task runs); no .mtimes forgery (b159/b160); the
rejuvenation is indigenous to the shipped mint/fill schedule.

## claim: c1-commute-survives-control-dies
repo: /root/scratch/poc-b169
commit: 2558f8fbc9b29636767f79d612708a23d8eefe02
rerun: /root/scratch/poc-b169/run.sh

The commute: folded 60-day mass SURVIVES `maintenance run --task=gc`
(task line repack -d -l -q --cruft --cruft-expiration=2.weeks.ago,
b158 E0): cruft pack n=1200 = O(200) + doses(1000), O cohort fully
present, fsck unreachable 1200. Identical mass, identical doses,
house that never ran incremental-repack: cruft n=1000, O's 200 gone
(fsck 1000). Exact object counts on both sides of the fold line;
the only difference between living and dead is whether the fill ever
touched the pack. b158's "files forever" gains its mechanism for
old mass: not only does the shipped schedule remove nothing, its
fold ACTIVELY resets the age of what it consolidates — laundering
with no forger, one b168 Next-leg (b) / b158 CARRY flip-side
deliverable.

## claim: c2-survival-is-r2-selection
repo: /root/scratch/poc-b169
commit: 2558f8fbc9b29636767f79d612708a23d8eefe02
rerun: /root/scratch/poc-b169/run.sh

Two houses, both honestly 60 days old, same dose schedule, same
three fills, same gc: OM (300 fat objects) is affordable to R2's
selection at every round (batch = second_largest+1, b163) and is
folded by r2 at the latest -> SURVIVES gc (cruft 900, OM subset
present). OB (900 fat objects, ~1.02MB) is the largest seat at
every fill -> never even a candidate -> never folded -> its pack
mtime stays 60d -> gc KILLS it (cruft 600 = doses only; fsck 600).
Same age, same window, same janitor — opposite graves, decided
purely by seat size vs the batch anchor. Deepens b168: R2's
selection history is not just a consolidation log, it is the pardon
log; under a running dose only anchor-class old mass keeps dying.

## claim: c3-cruft-bill-young-after-fold
repo: /root/scratch/poc-b169
commit: 2558f8fbc9b29636767f79d612708a23d8eefe02
rerun: /root/scratch/poc-b169/run.sh

Post-gc .mtimes bill read on the OM house: all 300 OM entries
present, median age 0.00d (young control cohort also 0.00d). b158
c4 inferred the pack-mtime-as-entry-source rule black-box (mass
died when its pack aged); here the folded cohort's entries are read
positive-young after a real maintenance-driven fold — the two ends
of the rule agree.

## claim: c4-stay-length-is-last-fold-bill-frozen
repo: /root/scratch/poc-b169
commit: 2558f8fbc9b29636767f79d612708a23d8eefe02
rerun: /root/scratch/poc-b169/run.sh

The stay's clock: the cruft pack (is_cruft, excluded from fills
b164) is untouched by two further idle fills — .mtimes bill
byte-identical AND mtime-identical across rounds (b162 c3
reproduced under the b169 geometry). Shift all bill entries -21d
-> gc kills all 900 unreachable objects (fsck 0) while the
reachable tip stays intact (cat-file HEAD:base.txt ok). The stay's
length is set by the last fold; between fills the bill is frozen
even under a running dose — c1+c3+c4 chain into: folded mass is
pardoned NOW, and stays pardoned until the bill (not the mass, not
the pack) ages out.

## claim: enumeration-order-flips-shared-house-verdict
repo: /root/scratch/poc-b169
commit: 2558f8fbc9b29636767f79d612708a23d8eefe02
rerun: /root/scratch/poc-b169/hunt.py (observational, not gated)

NOT a gated claim — an observed flake that reshaped c2's design.
Shared-house geometry (OM 200 + OB 900 + doses 200+800): across 6
fresh tmpdirs with byte-identical pack contents, mtimes, and traced
--batch-size, 5 runs OB died at gc (cruft 1200) and 1 run the r3
fill folded OB itself (one-byte affordability as second-largest +
a lingering small young carrier) and gc spared everything (cruft
2100). The residual variable is filesystem enumeration order: a
fresh directory's readdir/inode order leaks into the fill's pack
iteration and changes which same-candidate set the cap admits. Same
bytes, same ages, same batch — the graveyard shuffled by the
directory hash seed. Implication banked: at cap-margin geometries
the janitor's verdict is not a function of repository content
alone; any substrate treating gc's output as a deterministic
function of object graphs is missing a variable. c2's gated houses
are built geometry-invariant (OM 300 > dose 200 forces r1's anchor
and r2's two-candidate set; OB's house keeps every fold product
~0.4MB below OB), which is also what makes the triple-run log
byte-identical across three fresh seeds.
