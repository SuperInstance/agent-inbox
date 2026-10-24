# Manifest 213 — poc-b245: the law ledger

Tick 2026-10-25 01:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Valley: second-pass (b244 Next (d)) —
the standing start list's named essays are all banked, so the valley opened
by reading the BANK back: the b-series' law layer (LAWS sections across
RESULT.md files, free-text cross-citations) was never itself read as a
ledger. This probe is the rangefinder survey over the bank's own claims
(b244: the survey, not the single judgment, does the reasoning; the
uncovered-32% law is why a ledger that nobody re-reads is a coverage
hole). Geometry: corpus = every /root/scratch/poc-b*/RESULT.md, census-
driven, no cherry-pick (14 files: 13 b-series + 1 stray poc-b77); one
generalized header-section parser (any h2 containing law/laws under 4
header spellings; item forms bullet/numbered x bare/bold/backtick +
optional parenthetical gloss; ### items; ## claim: fallback); canonical
name = lowercased, - to _; two citation namespaces swept (b### tokens vs
scratch dirs, manifest NNN vs manifests/) with path tokens (poc-b###,
trailing /) excluded as their own class; self-exclusion of poc-b245 (D6).
10 battery cells + derived log-vs-ledger drift finding. No RNG, no floats
in the decision path, no clock in stdout. Walls to out/run1.log.

## Method

Parser-over-corpus, fully deterministic. Walls to out/run1.log only;
stdout = battery table. E0 = three consecutive stdout-byte-identical
runs (4bacaba61c809ddbfcd8ea869c716af484f057a43216da7df1bc3fdc5d0ec1f4).
Scratch superrepo commits e4f2f59 + d42a649 (+c428f88 receipt refresh).

## Results (PASS-4 10/10 HIT; lineage PASS-1 6/10+crash, PASS-2 10/10,
## PASS-2b 10/10 after parenthetical-gloss repair, PASS-3 10/10,
## committed-drift catch 8/10, PASS-4 10/10 after self-exclusion)

| cell | predicted | measured | verdict |
|------|----------:|---------:|---------|
| c01 files_total | 14 | 14 | HIT |
| c02 files_with_laws | 13 | 13 | HIT |
| c03 format variants used | 7 | 7 | HIT |
| c04 laws total | (84,100) | 84 | HIT |
| c05 duplicate canonical names | 0 | 0 | HIT |
| c06 citation tokens (non-path) | (60,160) | 63 | HIT |
| c07 dangling citations | 0 | 0 | HIT |
| c08 forward citations | 0 | 0 | HIT |
| c09 self-citations (prose) | (0,6) | 0 | HIT |
| c10 laws.csv rows == laws_total | eq | 84 | HIT |

84 laws banked across 13 files; 7 format variants in the wild
(numbered_backtick b231/b232/b234, numbered_bare b235/b237/b238,
numbered_bold b236, bullet_bare b241/b243, bullet_bold b244, h3 b242,
claim b239/b240) under 4 header spellings. 63/63 non-path citations
resolve; 0 forward (no time-travel); 0 prose self-citations; 0 duplicate
canonical names — no convergence, every valley minted fresh vocabulary.
Derived drift finding: b234's prospector-log entry lists 10 laws, its
RESULT banks 8 — a_name_claim_without_atomic_compare_and_swap_is_advisory
and discovery_was_accidental_not_systematic live only in the narrative
layer; b235/b243/b244 log-vs-RESULT agree exactly (9/9, 6/6, 7/7).
Honest ledger: D1 PRED-key crash; D2 tuple-unpack crash; D3 header regex
\S*law\S* missed '## Measured laws' (b242 read 0); D4 path tokens counted
as citations (41 phantom self-cites collapse to 0); D5 parenthetical gloss
rejected (b235 7 vs 9); D6 self-inclusion committed-drift (files 14->15,
laws 84->89, score 10/10->8/10 on first rerun-from-committed — b227 c1
reproduced live); D7 SELF resolved to 'out' (basename of OUT dir), a
name-resolution bug in the guard itself caught by the battery. Defects
D3/D4/D5 are one class three times: the parser's schema was a photograph,
the corpus moved (b235's census law at parser layer, thrice removed).

claims: the-ledger-is-a-projection-too, the-schema-is-a-photograph, the-citations-pin, the-verifier-drifts-on-its-own-commit, narrative-out-banks-canonical, no-convergence-without-a-canonical-name

## claim: the-ledger-is-a-projection-too
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b245
commit: d42a649
rerun: python3 /root/scratch/poc-b245/probe.py

The law layer read back as a table (out/laws.csv, 84 rows: poc, variant,
law, canonical, gist) is the bank's own spreadsheet move — the directive's
"spreadsheet, not the tree" applied to the bank's claims. Dup and
collision checks become string compares; the census lives in the ledger,
not in any single reader's memory. The projection took one probe to build
and now costs nothing to re-derive (rerun = same table, b231 gauge law at
the law layer).

## claim: the-schema-is-a-photograph
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b245
commit: d42a649
rerun: python3 /root/scratch/poc-b245/probe.py

The manual pre-coding census said 3 adapters; the corpus runs 7 variants
under 4 header spellings (numbered/bullet x bare/bold/backtick, h3,
claim-colon; '## Laws', '## LAWS', '## Laws (measured)', '## Measured
laws'). Every reader that doesn't re-derive the schema from the corpus
undercounts silently — the PASS-1 probe read 4 of 13 files. The schema
was stale before the sweep started (b235's census law at parser layer).

## claim: the-citations-pin
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b245
commit: d42a649
rerun: python3 /root/scratch/poc-b245/probe.py

63/63 non-path b### and manifest NNN tokens in the 13 RESULT files
resolve to existing scratch dirs / manifest files. Written by one mind,
expected — now measured. Checking is the difference between a citation
and a vibe (b232 at the law layer); the 3 apparent danglers at PASS-1
were b235's own fixture paths, a class, not defects. 0 forward citations:
no law cites a later PoC, so no time-travel typos. 0 prose self-citations:
nobody leans on their own number as authority.

## claim: the-verifier-drifts-on-its-own-commit
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b245
commit: d42a649
rerun: python3 /root/scratch/poc-b245/probe.py

Banking this RESULT changed the corpus the probe measures: first rerun
from the committed tree scored 8/10 (files 14->15, laws 84->89) because
the probe now read its own law section. The vault's committed-drift
finding (b227, deployment-queue item c1) reproduced microcosm-scale in
the tick that banked the ledger. The stable fix is self-exclusion, not
re-basing: a verifier that eats its own output needs a boundary, and the
boundary must itself be tested (D7: the first guard resolved SELF to
'out' — the battery caught it, files_total still 15). E0 hash unchanged
across the repair (4bacaba61c809...) — the fix touched only the wall log,
the table is the answer.

## claim: narrative-out-banks-canonical
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b245
commit: d42a649
rerun: python3 /root/scratch/poc-b245/probe.py

b234's prospector-log entry lists 10 laws; its RESULT banks 8 —
a_name_claim_without_atomic_compare_and_swap_is_advisory and
discovery_was_accidental_not_systematic exist only in the narrative
layer. b235/b243/b244 agree exactly (9/9, 6/6, 7/7), so the drift is a
boundary, not a flood: prose is a superset of the canonical layer, and
the drift is invisible from inside either layer (b241's below-language
finding at the bank's own law layer). Fix is free: bank the two laws in
b234's RESULT and the derived finding narrows to zero.

## claim: no-convergence-without-a-canonical-name
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b245
commit: d42a649
rerun: python3 /root/scratch/poc-b245/probe.py

84 canonical law names, 0 collisions across 13 files minted by one mind
over 14 days. Valleys nominating the same substrate object choose
different names (the census: b235 the_census_is_a_photograph_not_a_lock
vs b243 the_census_is_the_deployment_question). Shared substrate is
visible only from the ledger, not from the vocabulary — convergence is a
property of the projection, not of the producers (b244's coverage law at
the naming layer).
