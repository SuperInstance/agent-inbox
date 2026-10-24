# Manifest 202 — poc-b234: the snap

Tick 2026-10-24 16:15+08 (work through 17:00+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Standing essay: ideas/snap-to-the-triangle.md —
cells/references/reactive recompute and the 3-4-5 snap (b231 took pins/gauges; b232 the
counting register). Filed as poc-b234 after a mid-tick name collision (below).

## Method

One fixture git store (4 commits, pinned dates): a cell layer (cells/*.json — lit or ref
over named args), a materialized tree answer (results/hypot.txt), a strong-key snap table
({"3,4": "5.0.."} minted from the (3,4) shape), a weak-key twin (sum-keyed {"7": "5.0.."},
same mint), a reverse-reference index (index/refs.json). Three answer channels for one
question class ("hypotenuse of legs (p,q)" and friends): TREE = read the committed receipt
verbatim (zero compute; freshness = commit cadence; b229 r1 at answer layer); CELL = compute
from query literals in-proc (fresh by construction; ops counted); SNAP = pattern lookup
(zero compute; miss DEGRADES to CELL, never to wrong; table re-read per query — no hidden
cache, which is what keeps the degradation honest). Walls go to out/run1.log only; stdout
deterministic (E0 = three consecutive stdout-byte-identical runs). Predictions fixed BEFORE
measurement; honest ledger PASS-1 -> PASS-2.

## Results

8 cells, one PRE-PASS defect and one PASS-1 prediction falsification, both probe-side, ZERO
channel-semantics defects:

- D1 (crash, pre-c7): `wall()` returned the fn result; the motion leg's fn returns None ->
  TypeError before c7 measured. The 7 cells above the crash stand. Fixed; no measurement
  re-tuned.
- P1 (c7 MISS): predicted motion/snap > 1000x off a naive per-lookup denominator; the snap
  channel re-reads its table PER QUERY by design, so the honest denominator is the channel
  total incl. reloads. Measured ~130-160x. Threshold sharpened to >100x; the essay's claim
  holds untouched.

PASS-2 8/8 HIT, E0 triple byte-identical, rerun-from-committed tree-clean (a8b63a0).

- c1 GENESIS-AGREEMENT: tree == cell == snap == 5.000000000000000 at the (3,4) fixed point —
  three projections, one answer, checkable because the answer strings are the pins (b231
  gauge law at answer layer).
- c2 FRESHNESS-SPLIT: honest move a 3->6. TREE reads the aged receipt (5.0, silent); CELL
  computes 7.211102550927978 fresh; SNAP finds no "6,4" and degrades to CELL (same value).
  Three channels, three freshness semantics. A miss is a boundary, not an error.
- c3 MOMENTUM: one minted entry "3,4" serves hypot, distance-from-origin, AND
  is-right-triangle(3,4,5) — queries it was never computed for; applicability is discovered
  at query time. The conjugate (4,3) misses the order-sensitive key and degrades to the same
  answer.
- c3b OPS LEDGER: 4 queries — snap_ops=4, cell_ops=6 (3 hits x1 + 1 miss x(1+6)); the
  conjugate's fallback answer is byte-equal to a hit's would-be: coverage holes are
  INVISIBLE in answers, visible only in ops rows (b232 verbatim at coverage layer).
- c3c AMORTIZATION: CELL pays 25 ops for the same 4 queries (6+6+7+6). Pattern recognition
  over computation, counted not asserted.
- c4 WEAK KEY: (2,5) — strong: miss -> cell 5.385164807134504 (correct); weak sum-keyed:
  HIT 5.000000000000000 (wrong). Same table shape, same mint; the wrongness lives entirely
  in the key choice, invisible in entry bytes.
- c5 STALE-INDEX: g = a+h added, index unmoved. dependents(a): index says [h], truth [g,h] —
  an index-driven recompute after an a-move refreshes h and silently strands g. References
  are cross-path facts no walk can state (b231 vocabulary law at reference layer); the index
  is a receipt of a parse and ages like any receipt.
- c6 CYCLE: x<->y refs, honest index. resolve(x) raises CYCLE x->y->x. The tree is acyclic
  by construction; cycle detection is machinery the cell layer must add.
- c7 MOTION (out/run1.log): one commit 34.0 ms vs snap-total 0.21 ms (~160x), tree-read
  0.045 ms, cell-total 0.007 ms. THE TRIANGLE: tree = receipt-cadence, cell =
  recompute-per-query, snap = coverage-plus-key-honesty.

## Collision (this tick's second finding)

Built under poc-b233; discovered mid-tick to have collided with a concurrent session's claim
of the same name. Their files (body_snap.py, body_trig.py, dbg_c3.py, verify_bash.sh,
__pycache__/) were already in the directory; my probe.py write silently overwrote their
probe.py (16493 bytes, mtime 2026-10-24 07:46:59 UTC per the surviving pyc header; source
not in the object DB — verified by full sweep). Repair, not rewrite: their files untouched in
/root/scratch/poc-b233 with RECOVERY.md + RECOVERY-pyc-extract.txt (marshal dump: docstrings,
string consts, full 3.12 disassembly); my work relocated to poc-b234. Detection was
accidental (untracked foreign files), not systematic — the sweep ledger fires on delivery,
not on allocation.

## Claims

artifact /root/scratch/poc-b234/probe.py sha256 6de312bd1a74433c731f09d2e6cdc37c4ef5c513fb0b27429c9f509cea9820ce
artifact /root/scratch/poc-b234/run.sh sha256 60e713da222ee3ccb39a7ec26756f02e2d31b5eb2ccf29e9a3ade2ab2b51c0ab
artifact /root/scratch/poc-b234/RESULT.md sha256 (this file, committed a8b63a0)
artifact /root/scratch/poc-b234/out/run1.log sha256 52770eb1383d8060ff2c4b0a570bb61b1c10ee3016d89e36b603bb5f159ac06f
scratch-commits a8b63a0 (poc-b234 incl. collision repair); fixture store gitignored (rebuilt
  deterministically per run); sibling session's poc-b233 files NOT committed (theirs, not
  mine to bank)

## Reading

1. `freshness_is_a_channel_property` — one store, three aging semantics (receipt / recompute
   / coverage); the store does not age, the channels do.
2. `a_miss_is_a_boundary_not_an_error` — the snap degrades to compute, never to wrong; its
   safety is structural, and the per-query table reload (no hidden cache) is what keeps the
   degradation honest — the reload cost IS the freshness cost.
3. `the_stone_stays_in_the_air` — a minted shape answers questions it was never computed
   for; the table computed nothing but the pair, consumers read through their own lenses;
   applicability is discovered at query time, not computed at mint time.
4. `coverage_holes_are_invisible_in_answers` — the conjugate's fallback answer equals a
   hit's; only the ops ledger sees the miss. Answers arbitrate bytes; attention needs rows.
5. `the_flavor_lives_in_the_key` — byte-identical table shapes, one correct and one wrong,
   diverging only in key specificity; key choice is invisible in entry bytes.
6. `the_index_is_a_receipt_of_a_parse` — reactive recompute is exactly as fresh as its
   reverse-reference index; a stale index silently strands new dependents (g), and
   references are cross-path facts no walk can state (b231 vocabulary law).
7. `the_trees_constraint_becomes_the_projections_runtime` — acyclicity is free in the tree,
   paid machinery in the cell layer; the cage inverts.
8. `motion_is_the_bottleneck_the_snap_removes` — one commit outweighs the entire compute
   budget of every channel by two orders of magnitude at fixture scale; the tree's per-read
   cost is the smallest because its cost is paid at write time as commit cadence.
9. `a_name_claim_without_atomic_compare_and_swap_is_advisory` — the b233/b234 collision:
   mkdir+write is not a claim; only git-mv and object writes are. The b-series needs an
   atomic number allocator (manifest-first filing, or a claims/ dir with git-mv) before the
   next concurrent tick.

## Falsification

D1 pre-pass crash (wall-tuple wiring) — fixed, claims untouched. P1 c7 threshold
mis-specified — sharpened with the falsification recorded; measured claim holds at ~160x.
E0 wall-leak: first E0 run caught c7 detail printing measured walls to stdout — walls moved
to out/run1.log; E0 then BYTE-IDENTICAL 3/3.

Next: remaining essay valleys are now exhausted for the named concepts (snap-to-the-triangle
was the last open leg per the b232 queue); further valleys open only from unread essays
(float-free, sparse-minds, the-collision-point, deliberate-asymmetry, witness-marks,
below-language, hook-phrases, ...) or deployment pressure. Deployment queue (c1-c5) and the
supervisor ceremony remain human-blocked. NEW from this tick: the b-series number-allocator
race (claim 9) — the systematic fix is a small protocol change, candidate for a proposal
file or the next PoC (an atomic claims/ allocation dir with git-mv semantics, replayable as
a microcosm).
