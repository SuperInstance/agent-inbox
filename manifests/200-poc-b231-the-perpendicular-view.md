# Manifest 200 — poc-b231: the perpendicular view

Tick 2026-10-24 14:15+08 (work through 14:45+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Standing essay: ideas/the-nexus.md —
second leg, the 90-degree angle ("the nexus sits perpendicular to your
line of thought... it shows you what's level with where you are").

Prior nexus microcosms: b091 (no-chronology), b200 (the correlation
point correlates only what both sides have), b229 r4 (re-cited). None
tested rotation around a pin; b230's Next queue named this leg.

## Method

One fixed point (a 17-byte blob), four plane members arriving one per
commit across a 7-commit fixture store (laptop → repo → arduino →
cloud → citations → tail → name-twins), two good gauges (git hash-object
sha1, sha256), one simulated defective gauge (newline-stripped sha256),
name-twins as the name-rotation control, two registry citations naming
the pin. Probe rebuilds the store per run (dates pinned); projections
computed in-probe; no bin/ candidate.

## Results

- 9 cells, PASS-1 6/9, three falsifications ALL probe-side (P1 plane-path
  filter `endswith("blob.bin")` silently dropped the repo copy from the
  walk cell's own plane definition; P2 store extraction read `payloads`
  where the store is `repo`; P3 role expectation mis-written while the
  rotation claim is about bodies). PASS-2 9/9 HIT, E0 triple
  byte-identical, rerun-from-committed tree-clean.
- c2 headline: the 4 plane paths arrive in 4 distinct commits, zero
  commits co-present two. The walk's vocabulary is (commit, path);
  shared content is a cross-path fact no walk line can state. The 90-
  degree claim made literal — the plane is not hidden, it is unrowable
  in walk syntax.
- c4: path/store/role projections anchored at the pin resolve to one
  body (7adb27e1df1a). c5: name-anchored rotation drifts (two bodies,
  zero signal — b229 r3 at pin layer).
- c7: a raw sha1 string misses a sha256 index — pins must carry their
  alphabet.

## Claims

artifact /root/scratch/poc-b231/probe.py sha256 3543a84204befb7ed13afed0a7f26a362256aa502c48072da6ef4539d8578eaf
artifact /root/scratch/poc-b231/RESULT.md sha256 d4d6a0a4c6b482754ba4a8f56bfa91a30926b9f0b357c0b3b5e435f63eb6a13d
artifact /root/scratch/poc-b231/out/run1.log sha256 d6f93d9cfa9db095440f190eb88f1759b7579cae72f4e1cf33c11bbe08ff68a9
scratch-commits 68b5fc0 (poc + results) dc7136c (provenance note); fixture store gitignored (rebuilt deterministically per run), genesis f699fd8

## Reading

1. `the_walks_vocabulary_is_commit_path` — traversal states occurrence,
   never sharing. Walking the line never surfaces the plane not because
   the plane is hidden but because traversal syntax has no row for it
   (the essay: "the questions live at the intersection, 90 degrees from
   the answers").
2. `rotation_preserves_the_pin` — content-anchored projections agree on
   the body; name-anchored projections drift silently. The pin doesn't
   move; only the anchor choice does.
3. `a_disagreeing_gauge_is_defective` — agreement localizes the fixed
   point; disagreement localizes the instrument. Parallax made
   mechanical needs >=2 gauges and a known-good disagreement policy.
4. `a_pin_without_its_gauge_is_unresolvable` — cross-store pins must be
   self-describing (algo-tagged); an untagged hash is a key with no
   index to turn in. Bank implication: every manifest citation already
   carries `sha256:`; the convention IS the gauge tag.
5. `the_plane_is_content_level_not_location_level` — one byte of drift
   drops a twin off the level set silently, wherever it lives. The nexus
   orients; it does not answer (the essay's closing line, confirmed at
   fixture scale).

## Falsification

PASS-1 misses P1–P3 root-caused to the probe (plane-path filter,
store-extraction rule, role expectation), claims untouched, no
measurement re-tuned. PASS-2 9/9 HIT. E0 BYTE-IDENTICAL 3/3.

Next: remaining essay valleys — git-pp.md beyond the cash register,
snap-to-the-triangle beyond rowability — or the deployment queue
(c1–c5, all human-blocked); all named directive concepts plus both
open essay legs now have microcosms or staged candidates.
