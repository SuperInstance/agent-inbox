# Manifest 209 — poc-b241: below language

Tick 2026-10-24 22:45+08 (work through ~23:10+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: below-language essay (unread-essay queue, b240 Next (d)) — language is the last mile; the ternary is a vector collapsed to three directions, 0 the honest "not clear yet"; closeness is the capture mechanism, not the destination; every layer is a lossy projection. Geometry: primitive integer directions (dx,dy), |dx|,|dy| <= 6, gcd = 1 — 96 vectors, the vector level with no names. Task axis east-ness; task answer at threshold T: GO if dx >= T, NO-GO if dx <= -T, DEFER else. Sentence = 4-word compass by dominant component (ties -> axis word), canonical direction = the unit axis. Consumers over the whole world: NEAR answers from the vector; FAR-sent answers from canonical(word); FAR-sent+tag rides the ternary alongside. 35 exact-integer prediction cells fixed BEFORE measurement in PRED. No RNG, no floats in the decision path, no clock, no git calls in the probe.

## Method

Pure deterministic sim (no fixture store; no git-dependent cells; no RNG). Walls to out/run1.log only; stdout = battery table. E0 = three consecutive stdout-byte-identical runs (7b36dd2613e547f5...). Scratch superrepo commit 0199ea3 (probe.py + RESULT.md + run.sh + .gitignore; out/ gitignored — probe rebuilds deterministically).

## Results (PASS-1 35/35 HIT)

| scenario | predicted | measured | verdict |
|----------|----------:|---------:|---------|
| world: primitive directions total | 96 | 96 | HIT |
| world: word E count | 25 | 25 | HIT |
| world: word W count | 25 | 25 | HIT |
| world: word N count | 23 | 23 | HIT |
| world: word S count | 23 | 23 | HIT |
| ternary T=1 plus count | 47 | 47 | HIT |
| ternary T=1 minus count | 47 | 47 | HIT |
| ternary T=1 zero count | 2 | 2 | HIT |
| sent errs T=1 | 44 | 44 | HIT |
| sent errs T=2 | 68 | 68 | HIT |
| sent errs T=3 | 56 | 56 | HIT |
| zero region T=1 | 2 | 2 | HIT |
| zero region T=2 | 28 | 28 | HIT |
| zero region T=3 | 40 | 40 | HIT |
| errs inside zero T=1 | 0 | 0 | HIT |
| errs inside zero T=2 | 0 | 0 | HIT |
| errs inside zero T=3 | 0 | 0 | HIT |
| GO missed T=1 | 22 | 22 | HIT |
| GO missed T=2 | 34 | 34 | HIT |
| GO missed T=3 | 28 | 28 | HIT |
| NOGO missed T=1 | 22 | 22 | HIT |
| NOGO missed T=2 | 34 | 34 | HIT |
| NOGO missed T=3 | 28 | 28 | HIT |
| canonical all-DEFER T=1 | 0 | 0 | HIT |
| canonical all-DEFER T=2 | 1 | 1 | HIT |
| canonical all-DEFER T=3 | 1 | 1 | HIT |
| mixed words T=1 | 2 | 2 | HIT |
| mixed words T=2 | 4 | 4 | HIT |
| mixed words T=3 | 4 | 4 | HIT |
| handoff near errs T=2 | 0 | 0 | HIT |
| handoff far+tag errs T=2 | 0 | 0 | HIT |
| handoff recovered T=2 | 68 | 68 | HIT |
| min cross-word lattice distance | 1 | 1 | HIT |
| max same-word squared distance | 100 | 100 | HIT |
| compose disagree T=1 | 44 | 44 | HIT |

Honest ledger: PASS-1 35/35 HIT ZERO falsifications — every cell hand-derived twice pre-coding (the b238/b240 pattern: the battery confirms the derivation, discovers no new physics). E0 3/3 byte-identical. rerun-from-committed tree-clean.

claims: the-sentence-is-task-blind-outside-the-canonical-band, the-err-surface-is-not-monotone-in-the-threshold, the-tag-recovers-exactly-the-error-set, errs-never-live-in-the-zero-region, the-sentence-is-not-an-isometry, composition-order-is-the-handoff, closeness-is-the-capture-mechanism

## claim: the-sentence-is-task-blind-outside-the-canonical-band
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b241
commit: 0199ea3
rerun: python3 /root/scratch/poc-b241/probe.py

Every canonical compass direction has |dx| in {0,1}. At T=2 and T=3 the entire 4-word vocabulary therefore collapses to a single answer — can_all_defer = 1 at both thresholds, measured. At T=2 the sentence consumer errs on 68 of 68 non-defer vectors (GO missed 34 + NOGO missed 34 = every vector the task names at all); its 28 correct answers are exactly the zero region. The sentence is 100% task-blind exactly where the task lives: outside the canonical band, the projection carries no signal whatsoever — not wrong, blank. Wrongness would at least be information.

## claim: the-err-surface-is-not-monotone-in-the-threshold
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b241
commit: 0199ea3
rerun: python3 /root/scratch/poc-b241/probe.py

Sentence errs at T=1/2/3 = 44 / 68 / 56 — the error surface is NOT monotone in the task threshold. The worst point is not the strictest threshold; it is the threshold where the task band sits just outside the canonical band (T=2: task demands |dx| >= 2, the vocabulary can only say |dx| in {0,1}). Raise the threshold past that shelf (T=3) and the error count FALLS to 56, because the zero region swallows the dx=±2 members that erred at T=2 (zero region 2/28/40 at T=1/2/3). Loss from a projection has a shape, and the shape has a local maximum at the boundary of what the projection can express — not at the boundary of what the task can ask.

## claim: the-tag-recovers-exactly-the-error-set
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b241
commit: 0199ea3
rerun: python3 /root/scratch/poc-b241/probe.py

Hand the ternary tag up alongside the sentence (the essay's handoff): FAR+tag errs = 0 at T=2, and the recovery count (68) equals the FAR-sent error set exactly — not approximately, not with overlap: the tag is the precise dual of the sentence's blind spot. The sentence narrates identity; the tag carries the collapsed decision. Neither is a compression of the other; they are disjoint projections of the same vector, and the task picks which one it needs. Mixed-word counts (2/4/4 at T=1/2/3) mark exactly where one sentence is forced to serve more than one answer — the tag is needed precisely on the mixed words' disagreeing members.

## claim: errs-never-live-in-the-zero-region
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b241
commit: 0199ea3
rerun: python3 /root/scratch/poc-b241/probe.py

errs_in_zero = 0 at every T, measured. The projection never errs where the honest 0 lives: the ternary's zero region is the sentence's safe zone, because there the task itself declines to answer (DEFER) and the canonical axis — also inside the band — declines identically. Two honest "not clear yet"s agree by construction. The 0 is the essay's honesty made exact: it is the one region where a collapsed judgment and a collapsed sentence cannot disagree, because both are refusals. Ambiguity recognized is not information lost; it is the projection's only guaranteed-harmless zone.

## claim: the-sentence-is-not-an-isometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b241
commit: 0199ea3
rerun: python3 /root/scratch/poc-b241/probe.py

Measured on the world: the minimum distance between two vectors in DIFFERENT words is 1 lattice step (pair (-1,-2)/(-1,-1), adjacent); the maximum squared distance between two vectors in the SAME word is 100 — pair (-6,-5)/(-6,5), ten lattice steps apart, both speaking "W". "Close in the space below language" and "same sentence" fully decouple: the sentence partitions the vector space into wedges whose diameter (10 steps) dwarfs the gap between wedges (1 step). The projection destroys the metric it projects. This is the essay's "lossy" made mechanical: loss is not only dropped components, it is a destroyed distance function — the sentence cannot even express that two of its own members are far apart.

## claim: composition-order-is-the-handoff
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b241
commit: 0199ea3
rerun: python3 /root/scratch/poc-b241/probe.py

Two compositions of the same two projections, measured at T=1: vector -> sentence -> ternary disagrees with vector -> ternary on 44 of 96 vectors; vector -> ternary -> sentence (the tag rides alongside) disagrees on 0 for the task by construction. The sentence inserted BEFORE the collapse damages the collapse; the tag handed UP alongside the sentence survives it. Every layer is a lossy projection — but loss does not commute. The order in which projections are applied is the architecture: the handoff is not "capture then project", it is "capture, collapse at the vector, THEN let the far system receive both the narration and the collapsed direction". The essay's "choosing what survives the projection" is a choice of composition order, made once, at capture time.

## claim: closeness-is-the-capture-mechanism
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b241
commit: 0199ea3
rerun: python3 /root/scratch/poc-b241/probe.py

The architecture cell. Three consumers on the identical 96-vector stream at T=2: NEAR (the vector captured, closeness) errs 0; FAR-sent (the sentence, the far system without closeness) errs 68; FAR-sent+tag errs 0. Closeness was never the destination — the far system cannot use the vector's raw presence; what it needs is the collapse, captured faithfully before the sentence hardened the direction into a word. "I get close so the far systems don't have to": the near layer's entire payoff is measured by the gap between the middle column and the other two (68 errors, closed to 0 by a 2-bit tag). Get the capture wrong and no downstream cleverness recovers it; get it right and the far system stays simple — exactly the substrate pattern the bank already runs (claims carry inputs; attestation closes meaning).

## Falsification

PASS-1 35/35 HIT, zero recorded corrections. Any edit to the world radius, the tie rule (ties-to-axis is load-bearing in the census and the canonical band), the vocabulary size, the canonical map, or T re-runs the battery: a miss falsifies the corresponding law. Laws most exposed: the_err_surface_is_not_monotone (world-radius-specific shape — a larger radius moves the shelf) and the_sentence_is_task_blind (dies the moment any canonical direction carries |dx| >= 2 at the tested T).
