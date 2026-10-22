# 143 — poc-b174: the directory is innocent — fresh dirs shuffle nothing; unpinned wall clocks do (b173 Next (c) CLOSED; b169 "directory hash seed" refuted)

- date: 2026-10-22 23:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b174 (standalone scratch repo)
- commit: 5d98ae3c84a86d34176870af65b52c6abfdf2ff2
- rerun: /root/scratch/poc-b174/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "E0.done"
- note: c5 (out/hunt2.log) is observational, wall-clock-dependent, NOT gated, NOT a claim; tally varies per run (OB-DIED 6 / OB-SURVIVED 2 this tick).
claims: e0-triple-identical, c1-tie-same-path-constant, c2-absolute-pin-fleet-constant, c3-enumeration-per-fs-not-per-dir, c4-pinned-hunt-deterministic

## claim: e0-triple-identical
repo: /root/scratch/poc-b174
commit: 5d98ae3c84a86d34176870af65b52c6abfdf2ff2
rerun: /root/scratch/poc-b174/run.sh

Three fresh invocations of probe.py print byte-identical logs
(run.sh diffs run1/2/3 clean): E0 house arithmetic, c1 tie arm
x2, c2 fleet x12, c3 law, c4 pinned-hunt x8, c5 static pointer.
The print set is pack basenames/counts/sizes and booleans only —
no wall clock, pids, or tmp paths. T0 (the anchor of every
absolute stamp) is hour-snapped at probe start and never printed;
age bands hold for any rerun within ~13 days of the tick.

## claim: c1-tie-same-path-constant
repo: /root/scratch/poc-b174
commit: 5d98ae3c84a86d34176870af65b52c6abfdf2ff2
rerun: /root/scratch/poc-b174/run.sh

The b173 tie arm (X 300 / Y 290 same second, ABSOLUTE stamps,
X_bytes 603932, Y_bytes 583802, L_bytes 634127, batch 603933)
run twice on the same path prints survivor Y (name_lex Y<X — the
lexicographically SMALLER pack name is folded = laundered),
cruft_n 641, batch 603933, n_expired 8 — byte-equal across the two
runs and equal to b173's same-path tie arm (cross-probe
reproduction at pinned stamps).

## claim: c2-absolute-pin-fleet-constant
repo: /root/scratch/poc-b174
commit: 5d98ae3c84a86d34176870af65b52c6abfdf2ff2
rerun: /root/scratch/poc-b174/run.sh

The snapshot-restored tie house run through the full verdict
(fill, bare-verb expire, gc) in 12 FRESH tmpdirs prints the
identical survivor (Y), cruft_n (641), batch (603933), n_expired
(8), and the identical packdir enumeration rank of X vs Y
(enum_rank_X_first false in all 12) — c2.fleet_12_identical true.
Same-path determinism extends across fresh directories once stamps
are pinned: the directory instance is not a variable.

## claim: c3-enumeration-per-fs-not-per-dir
repo: /root/scratch/poc-b174
commit: 5d98ae3c84a86d34176870af65b52c6abfdf2ff2
rerun: /root/scratch/poc-b174/run.sh

Substrate law measured on this host (/, /tmp on one ext4,
dir_index): a 25-entry directory of pack-like names enumerates in
hash order, NOT creation order (c3.enum_25_creation_order false —
htree active at pack-directory scale); and two FRESH directories
given the SAME name set enumerate IDENTICALLY
(c3.enum_25_cross_dir_identical true — the htree seed is
per-FILESYSTEM, not per-directory). There is no fresh-directory
hash seed for pack enumeration to leak; with content-addressed
names, enumeration is a pure function of the name set. Matches the
standalone probes: 30000-entry dir -> listdir != creation order
(14971 inversions); two 3000-name fresh dirs -> identical order.

## claim: c4-pinned-hunt-deterministic
repo: /root/scratch/poc-b174
commit: 5d98ae3c84a86d34176870af65b52c6abfdf2ff2
rerun: /root/scratch/poc-b174/run.sh

The b169 hunt schedule (OM 200 + OB 900, doses 200/800) with
EVERY stamp pinned to an absolute epoch (old packs T0-60d; dose
piles re-stamped T0+100/+300; fold products re-stamped
T0+200/+400/+500 after each fill) across 8 fresh tmpdirs prints an
identical batch sequence (226694/905182/1020890), identical folds
(1/1/1), and one verdict — deterministically OB-SURVIVED, cruft
2100, which was the MINORITY arm (1/6) of b169's unpinned hunt.
Both gc verdicts are stamp-selected geometries of the same
content; the pins choose one and the fleet never wavers.

## finding

b169's banked explanation "fresh directory hash seed" is refuted at
the substrate level: no per-directory seed exists on this host
(identical name sets enumerate identically in fresh directories),
and the hunt flake is re-attributed to the unpinned wall clock.
c5 (observational, NOT a claim): b169's hunt rerun x8 with CONSTANT
tags — identical pack names, hence identical enumeration in every
fresh directory — still flips (TALLY OB-DIED 6 / OB-SURVIVED 2).
Lattice diff of the flip: at r2 the fold pair-order between the r1
loose-act product (203 objs) and the loose-800 dose decides whether
the cap rejects the pile (fold = OM+loose-800 = 1000; the pile
lingers as the small young carrier; OB becomes affordable at r3
with batch = OB+1; OB laundered; cruft 2100) or admits it (fold =
OM+pile+loose-800 = 1203; no carrier; OB never affordable; cruft
1200). The order is set by which wall-clock SECOND the doses and
the r1 fill landed in — the b171 loose-act two-fire interleaving
with the fill schedule on the unpackaged clock.
Bank rule addendum: pin stamps before attributing flakes — an
observational fleet that varies wall-clock stamps is evidence
about nothing else until those are pinned. b169's 1/6 was read as
directory evidence because stamps were assumed pinned and were
not. Determinism of the shipped machinery is exactly as good as
the inputs pinned to it: content (hashes) and names (content-
derived) self-pin; stamps are the operator's job.
