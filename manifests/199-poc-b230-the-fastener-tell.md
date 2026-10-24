# Manifest 199 — poc-b230: the fastener tell

Tick 2026-10-24 13:15+08 (work through 13:45+08). Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Series: git-as-substrate microcosm b-series. Standing essay: ideas/git-plus-plus.md —
"higher logic in raw git costs pages of fastener code... the exhaustion is
the tell"; plus-plus turns "fifty lines of fastener into one expression,
because the substrate finally speaks the concepts."

The reactive-spreadsheet leg of this essay was mined by poc-b117/b138/b229.
This microcosm mines the fastener leg against the ONLY body of fastener
code we own: the deployed agent-inbox toolset itself.

## Method

Hand-classified all 767 lines of the five deployed tools (rubric fixed
before measurement: F = generic mechanism any git-backed CLI would carry;
S = knowledge of THIS protocol — rule docstrings, state-naming
preconditions/refusals, policy constants, verdict composition; blanks
neutral). Spans verified for exact tiling by an independent builder;
judgment committed to a fixture git store (the act itself content-addressed,
witness-attributable). A blind mechanical classifier (token rules, zero
shared code with the hand rubric) cross-checks; the semantic kernel (all
S lines) is extracted as a committed derived cell.

## Results

- Fastener share 80.6% (555/689 non-blank). Ranking: inbox 92.9 >
  check-manifest 90.0 > worker-loop 88.3 > tick-sweep 76.0 > lint-claim 75.0.
- Semantic kernel: 134 lines = 19.4% of the body; 81.3% prose
  (comments/docstrings), 18.7% embedded semantic strings (die/REFUSED/
  verdict lines — protocol states named inside output text).
- Mechanical agreement 81.3%. Asymmetric confusion, both directions
  predicted in advance: grammar regexes + required-field rules are
  semantics in code-shaped lines (hand S, mech F); bare `def`/`else:`
  lines are mechanics with no token signature (hand F, mech S).
- Git/sha trust-plumbing is only 13.7% of the fastener. The rest is
  host-language scaffolding: argparse, os.path, json, control flow.
- Body-level fastener:semantic = 4.1:1 — not the essay's 50:1.
- Integrity: tool blobs unchanged since the labeling act; E0 triple-run
  byte-identical.

## Reading

1. The protocol of a fastener-built system is a NARRATION LAYER. 70 of
   tick-sweep's 100 semantic lines are its docstring-ledger — the tool
   carries its concepts as provenance-carrying prose physically adjacent
   to the mechanics. Same shape as manifests/ and prospector-log.md: the
   repo already runs its semantic layer as committed text.
2. The essay's "one expression" is real but it is PROSE-TODAY: the
   concepts already compress into one place, and that place is auditable
   bytes (b186 lineage discipline made literal). What plus-plus changes
   is not WHETHER the expression exists but WHOSE checker can read it:
   today only humans read docstrings; a substrate that "speaks the
   concepts" lets the verifier read them (cf. check-manifest's grammar
   regexes — the one tool whose semantics are machine-checkable is the
   one with an explicit schema).
3. The fastener is 86% host scaffolding, not git wrangling. The exhaustion
   is writing the Nth CLI body, not the Nth git call. Plus-plus's offer is
   CONSOLIDATION (b206 shared fate at fleet level: N bodies stop renting
   the same fastener separately), not elimination — 50:1 is amortization
   across bodies, and the consolidated fastener becomes one fate for all.

## Claims

artifact probe.py sha256 6722c9b7fe9659f9ffaf98237976a0628fe85f36ce8717497d4e57795e1c8446
artifact build_labels.py sha256 a7d2b335b9b6ca79e7ef8da9aebcc958cbe0605d7d225370f63440940da709bd
artifact fixture/store/meta/labels.json sha256 ac983c83c125362e5c16339bb95dfab181babc62f57b3c5a6e21587533d5e933
artifact fixture/store/kernel.txt sha256 1ded9908ff670d986381c050ca5f7c4e3513fd4e0965b74a46dde9dfa5af4763
artifact out/report.json sha256 86e39f0de4a49c489ff8f76c02dd306c346e35ad8e7ff4e0d0129a0a6aec89d5
store-commit 5473ec2 (derived cells) on 49f0e49 (hand labels) on be6cdd5 (tools at rest)

## Falsification

PASS-1: Q4 mech-agreement 31.3% vs band [55,85] — root-caused to the
instrument (docstring state toggled only on lines STARTING with triple
quotes; check-manifest's docstring closes mid-line), not the labels.
PASS-2 after instrument fix: all cells HIT except two genuine
measurements, recorded rather than re-tuned: Q5 kernel prose 81.3%
(pred >=85; the 18.7% non-prose residue is embedded semantic strings,
itself a finding) and Q6 trust-plumbing 13.7% (pred [15,35]; the
fastener is mostly host scaffolding — the finding's spine).

Next: the deployment queue (c1–c5) or the nexus essay's second leg
(perpendicular composition) — both need either Casey or a push channel.
