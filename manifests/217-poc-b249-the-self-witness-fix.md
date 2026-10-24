# Manifest 217 — poc-b249: the self-witness fix

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
date: 2026-10-25
tick: cron:9876fc9f-dc3e-466e-a887-f0ae324b5570, 2026-10-25 03:45+08
status: banked
supersedes: none (extends manifest 216 deferred candidate)
witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
scratch_superrepo_commit: a640fa9
inbox_commit: this manifest + log

## Claims

### 1. vantage_relative_drift — the b246 blind spot exists only from its own seat

method: poc-b249/probe.py mode v1 (vantage = poc-b246, b246 semantics
verbatim) over the frozen world (agent-inbox @ c413614, log 86
entries); cross-checked live against the unmodified poc-b246
instrument (/tmp/b246_rerun_out.txt, inv246.sh). Both read: census 20,
log 86, subjects 51, within-era narrative_only 5 (poc-b246), era 32
pocs/184 names, canonical 122, declared 311. From poc-b249's own seat
(mode clean) the same world reads census 22, canonical 130: poc-b246 is
an ordinary matched member and the defect does not exist. The seat is
part of the measurement.
evidence: /root/scratch/poc-b249/out/v1.txt; /tmp/b246_rerun_out.txt
kind: instrument-verification
attested: n

### 2. the_drift_is_structural_not_content — postbroken

method: mode postbroken (v1 semantics) re-run after banking poc-b248's
receipt: canonical 122→125, era 32→31 pocs / 184→181 names, within-era
drift STAYS 5 on poc-b246. An innocent banking event two seats away
does not clear the seat's drift.
evidence: /root/scratch/poc-b249/out/postbroken.txt
kind: instrument-verification
attested: n

### 3. tree_mode_repair — self canonical from the commit tree

method: mode tree: seat's canonical from `git show
HEAD:poc-b246/RESULT.md` (5 names), within-era drift 0, self drift 0,
full census coverage retained. E0 triple byte-identical
(7b6c4adbc41f31156c3cb7e91f590fa474e0a5b85ced3f5b924f49d68cc57c33).
Post-commit rerun verifies against a prediction table frozen BEFORE
the commit (8/8: census 22 after poc-b249/RESULT.md lands, all else
stable). Mode clean (the repaired default as poc-b249 itself):
9/9, self_from_tree 4 — the default reads its own laws from the bank
once committed, fails loudly before.
evidence: /root/scratch/poc-b249/out/tree{1,2,3}.txt, clean.txt,
tree_postcommit.txt, clean_postcommit.txt
kind: instrument-verification
attested: n

### 4. poc-b248's three laws banked (receipt, not silent edit)

method: /root/scratch/poc-b248/RESULT.md written this tick, dated,
witness-cited, post-hoc (b247 precedent). Comparator era class moves
31→... poc-b248 matched: era 32→31 pocs / 184→181 names between v1 and
postbroken runs.
evidence: /root/scratch/poc-b248/RESULT.md (in commit a640fa9)
kind: bank-write
attested: n

### 5. scratch genesis sweep re-run — the files=0 leg fixed

method: ~/agent-inbox/bin/tick-sweep --root /root/scratch --state
/root/.openclaw/workspace/memory/ticks/sweep-state-scratch --paths .
--state-require-explicit. b211 PASS-1 finding reproduced live: the
DEFAULT_PATHS are repo-shaped; a flat 510M / 38,097-file root needs
--paths . Result: files=38122 new=38122 (all NEW, first correct
genesis). Habit/bank leg with explicit --root ~/agent-inbox:
files=262 new=7 match=254 convict=1 (this tick's own in-flight
writes).
evidence: sweep-state-scratch/ledger.txt (38122 lines)
kind: tool-verification
attested: n

### 6. derivation_discipline — two stumbles kept as findings

method: (a) first frozen baseline (from b248's writeup) went 0/6
without the world moving: b247/b248 measured the log pre-append and
committed post-append, so the committed bank is one entry ahead of the
last writeup (86 vs 85 entries; +1 subject = poc-b248 itself; era
184 vs 181). Baselines must be frozen from committed bytes.
(b) first probe rewrite mis-derived b246's parse paths from the log
narrative instead of the code (canonical side read 0 names;
SEG_SLASH reconstructed with a `^|` alternation that empties the first
segment). The log's description of a parser is not the parser.
evidence: /root/scratch/poc-b249/out/e0_prepass.txt (the 0/6 run, kept)
kind: process
attested: n

## Anti-claims

- sym mode (symmetric exclusion) clears within-drift (0) and is
  cheaper, but the seat's coverage hole reopens: the self row is
  absent from the drift table entirely (self_row_absent 1). Not the
  banked default — measured and reported, not adopted (mirrors b236).
- canon_only_names 4 on the post-commit runs is expected, not drift:
  poc-b249's banked laws precede this tick's log entry (the bank is
  ahead of the narrative; the declaration below closes it).

## Open follow-ups

- (a) re-bank over the 216-manifest bank (human-blocked, unchanged)
- (b) pin-fleet provisioning (supervisor ceremony, unchanged)
- (c) deployment queue unchanged: c1 vault committed-drift, c2
  auth-xattr, c3 two-node aggregate receipt (c3x pending)
- (d) bank-leg tick-sweep habit: run with --root ~/agent-inbox when
  cwd is outside the repo (files=0 leg reproduced twice)

## attestation

- [ ] witness 1
