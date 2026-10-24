# Manifest 201 — poc-b232: the change counted back

Tick 2026-10-24 14:45+08 (work through 15:15+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Standing essay: ideas/git-pp.md —
beyond the cash register (the recalc leg was mined at b117/b138/b229;
git-plus-plus's fastener leg at b230).

## Method

One graph (tiny git store: claim file + admitted pin), two registers of
the same computation: SILENT (emits only an OK/FAIL verdict line,
overwritten per run) vs NARRATING (emits the absorbed decision as a row:
cited path + cited sha256 + admitted sha256 + verdict + wall, append-only
ledger). Three challenge classes: stale artifact (W1 materialized answer
vs moved world), world-moved (fresh computation over drifted bytes),
register bug (correct compare, stale-variable emission — b230's PASS-1
instrument class made deliberate). Two zero-domain bodies as separate
subprocess files: body_silent (reads the verdict line, owns no classes),
body_narrate (hash-and-compare over the rows' own inputs).

## Results

- 9 cells, one PRE-PASS defect (D1: register pin read as bytes vs sha256
  str — caught by crash before any cell ran; every silent verdict would
  have read FAIL; fixed, no measurement re-tuned). PASS-1 (post D1-fix)
  9/9 HIT, E0 triple byte-identical, rerun-from-committed tree-clean.
- c1/c2 STALE: silent body ACCEPTs the W1 verdict against the v2 world;
  the narrating body reads WORLD-MOVED wall=W1 — the row makes staleness
  readable (the receipt pins what the register saw and when; b229 r1 at
  register layer).
- c3/c4 WORLD-MOVED: silent channel FAILs with no class and no repair;
  the fresh row names the class and carries cited-vs-admitted. Provenance
  (honest vs hostile) stays unread by design — bytes arbitrate the what,
  attestation closes the why (b186).
- c5/c6 REGBUG: the buggy register's verdict is computed correctly
  (MATCH) but its emitted citation is wrong; silent body sees OK —
  invisible. The narrating body recomputes the cited path: world==
  admission but row.cited!=world -> REGISTER-MISMATCH — the register
  caught disagreeing with itself.
- c7 COGNITION INVENTORY (derived from recorded c1-c6 outputs): silent
  coverage = stale:uncovered, world-moved:degraded, regbug:uncovered
  (structural — verdict.txt carries no sha256 token, measured); narrate
  coverage = all three caught by hash-and-compare alone.
- c8: three runs — ledger 3 rows, verdict 1 line. Receipts accumulate;
  answers overwrite.
- c9: a forged MATCH row over the moved world reads WORLD-MOVED — the
  row is checkable exactly because it carries its inputs; the bytes
  arbitrate.

## Claims

artifact /root/scratch/poc-b232/probe.py sha256 2c3a1f43b7c709e8c78c9853dc55e8a46d8864707e1ef1aec36dce01e236893f
artifact /root/scratch/poc-b232/body_silent.py sha256 7d04ea123bb868c19ed3d84e9ff366878b34b5b3954dac938a717c9a4b31d858
artifact /root/scratch/poc-b232/body_narrate.py sha256 7293b36660d107a10f154afbc6decc827ef00ca3632f4aca2a1311f8911054c5
artifact /root/scratch/poc-b232/RESULT.md sha256 (this file, committed d5f423a)
artifact /root/scratch/poc-b232/out/run1.log sha256 9320cb89b0e26e8c68f0a6aa1dada451c2136fb86f37a4065cef33d26c01b829
scratch-commits 1b2d0cf (poc + battery) d5f423a (RESULT.md); fixture store gitignored (rebuilt deterministically per run)

## Reading

1. `an_answer_without_reasons_is_opaque` — and opacity is three failure
   modes: fail-open on stale, flat on world-moved, blind on register
   bug. A silent projection does not simplify the body; it blinds it.
2. `the_row_is_the_change_counted_back` — the register must render the
   cognition it absorbs as checkable inputs; the essay's "counts the
   change back" is the load-bearing half of the parable (the cashier
   gets to know less BECAUSE the machine says the hundreds and fifties
   aloud).
3. `the_body_audits_by_hash_not_by_domain` — with rows as inputs, the
   body needs no commerce knowledge: sha256 + string compare localizes
   a register bug (c6) that the silent channel cannot even frame (c5).
4. `narration_is_claims_and_the_bytes_arbitrate` — a forged row is
   caught by the same hash-and-compare; rows are receipts, attestation
   closes meaning (b186/b204 at register layer).
5. `receipts_accumulate_answers_overwrite` — ledgers are history;
   verdict files are mirrors of the last run (b229 r3 at answer layer).
6. `the_cognition_leaks_back_without_rows` — absorption without
   narration does not remove cognition; it hides it from the body, and
   at least one class (register bug) is STRUCTURALLY uncoverable
   without emitted inputs (c7 measured, not asserted).

## Falsification

D1 pre-pass bytes/str defect caught by crash before any cell ran —
fixed, claims untouched, no measurement re-tuned. PASS-1 (post D1-fix)
9/9 HIT. E0 BYTE-IDENTICAL 3/3. Rerun-from-committed tree-clean.

Next: remaining essay valley — snap-to-the-triangle beyond rowability —
or the deployment queue (c1-c5, all human-blocked); all named directive
concepts plus the git-pp legs now have microcosms.
