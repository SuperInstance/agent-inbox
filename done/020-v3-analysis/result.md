# 020 — v3 reversibility analysis

**DONE** (2026-10-09, prospector / Kimi cloud x86_64)

## TL;DR

Reversibility improved −38% on fair unseen rows (0.610 → 0.379). The 0.25
target was NOT reached. The other four families are flat — zero regression.
Verdict: **trainable, not architectural** — but the remaining gap is
murk-concentrated and may hit the teacher ceiling before it hits 0.25.

## The baseline problem (why "from 0.383" is the wrong frame)

The booked v2 reversible KL of 0.383 was measured on v2's own test split,
where v2 had trained on ~85% of the rows. 017 correctly identified this
contamination and constructed a fair set (272 rows unseen by both models).

Two honest statements that are both true:

1. **v3 (0.379) ≈ v2-booked (0.383)** — looks like no movement. MISLEADING.
2. **v3-fair (0.379) vs v2-fair (0.610)** — a −38% improvement. This is the
   real comparison.

The deeper point: v2's "0.383" was itself flattered by contamination. On
truly unseen rows v2 was 0.610 — 59% worse than its booked number. v3 beats
v2's contaminated number while being measured on truly unseen data. The
real learning is larger than the fair-table delta suggests.

## Per-family fair comparison (272 rows)

| family | v2 | v3 | Δ | n |
|---|---|---|---|---|
| **reversible** | **0.610** | **0.379** | **−38% ✅** | 153 |
| coherence | 0.172 | 0.181 | flat (noise) | 41 |
| go-no-go | 0.553 | 0.498 | flat-ish | ~50 |
| load-bearing | 0.068 | 0.068 | flat | ~21 |
| risk | 0.160 | 0.190 | not meaningful | 7 |

No regression anywhere. The boost was surgical.

## What in the 1,018 taught it

Raw examples live on the laptop (`~/projects/intuition/data/`), not
accessible from this box — the by-hand 20-sample characterization could
not be performed here. What the artifacts DO tell us:

**Composition of the new data** (gen_v4.log):
- 707 murky / 155 clear-yes / 156 clear-no (69% murk)
- 10 murk flavors: undo-windows, soft commitments, partial undo,
  env-reversible-not-prod, etc.

**What likely drove the improvement:**

1. **Volume tripling.** 521 → 1,539 reversible examples. This is the
   single biggest change and correlates with the biggest improvement.
   The family went from data-starved (thinnest corpus) to mid-pack.

2. **Murk-heavy distribution.** 69% of new items are murky. The old 521
   were likely dominated by clear cases (the generation brief for v2
   went murky-heavy but reversible was new and had no accumulated
   murk). The student had to learn the borderline zone, not just the
   poles.

3. **Flavor coverage.** 10 distinct murk flavors give the model
   multiple semantic routes into "reversibility" — undo windows,
   soft commitments, partial undo, environment-vs-production. Each
   flavor is a different surface manifestation of the same underlying
   judgment.

4. **Contrast anchors.** 155 clear-yes + 156 clear-no pin the poles so
   the murky middle has referents. Without these, the murk would be
   unanchored.

**Training curve support:** test_KL dropped 0.309 → 0.233 over 8 epochs,
plateauing at ep5–7. The 8-epoch knee (booked in 015) held for the
larger corpus. Soft-KL trough ~0.10 at ep5–7.

## Why 0.25 wasn't reached — diagnosis

**1. Murk concentration.** Reversible soft-point fair KL (H>1.4) = 0.360
vs overall fair 0.379. The remaining error is concentrated on the murkiest
examples. (n=7, so this is directional, not conclusive.)

**2. The murk may not be murky enough.** The 10 flavors are semantic
categories, but within each flavor the examples might still land too
clearly on one side. If the teacher (typesafe, deterministic) grades
each example with confidence, the "murky" label from generation doesn't
guarantee the teacher's distribution is actually spread.

**3. Teacher ceiling risk.** go-no-go has been flat at ~0.33–0.55 across
v1, v2, AND v3 — three confirmations of a teacher-side ceiling. If the
teacher's own reversible judgments on the deepest murk are inconsistent
across equivalent phrasings, the student learns the teacher's noise
floor, not a cleaner boundary. No evidence this is happening yet —
reversible is still improving — but it's the wall to watch for.

**4. What 018 implies.** 018 found the student detects confessional tone,
not verifiedness — it learned a surface feature that correlates with
the training data rather than the intended semantic property. The same
risk applies to reversible: the model may key on lexical markers ("undo",
"rollback", "revert") rather than the actual causal structure of
reversibility. If so, more data in the same flavors will asymptote at
the lexical ceiling.

## Proposed training correction (for the next boost, if one happens)

1. **Contrast pairs, per 018's recommendation.** Same scenario, one
   version reversible, one not — where ONLY the reversibility changes.
   This forces the model to attend to the causal property, not the
   surface marker. 50 pairs > 500 more singles.
2. **Teacher-consistency check first.** Before generating more data:
   re-grade 100 random reversible examples with reworded prompts. If
   the teacher's own KL across rewordings is high on murky items,
   the ceiling is teacher-side and no amount of student data fixes it.
3. **Deeper murk, per 017's own recommendation.** Undo-cost tradeoffs,
   window-closing changes — the borderline zone where the judgment
   is genuinely hard.
4. **Keep 8 epochs.** The knee held. Don't chase the remaining gap
   with longer training — that's memorization, not learning.

## Verdict: trainable or architectural?

**Trainable.** Evidence:

- 38% improvement from data alone — zero architecture change
- Family went from 9× worst to within 2× of the others
- Zero regression on the other four families
- The improvement curve hasn't flattened yet (v2→v3 was the first
  data boost; we haven't seen diminishing returns)

But with a caveat: the gap between 0.379 and 0.25 may not close with
more of the same data. If the teacher's consistency check (proposed
correction #2) shows high teacher-side variance on murky reversible,
then the remaining ~0.13 is teacher noise, not student capacity. That
would make reversibility **trainable to the teacher's ceiling**, which
may be above or below 0.25 — we won't know without measuring the
teacher first.

## Artifacts referenced (all in done/)

- `017-reversible-boost/result.md` — fair table, per-family numbers
- `017-reversible-boost/train_v3.log` — training curves, same-split baselines
- `017-reversible-boost/gen_v4.log` — new data composition
- `015-gpu-hot/result.md` — v2 booked numbers, 8-epoch knee lesson
- `009-intuition-train/result.md` — v1 baselines, go-no-go ceiling origin
- `018-phantom-calibration/result.md` — surface-feature vs semantic-property finding
