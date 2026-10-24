# 197 — poc-b228: intent-before-effect

The standing directive names intent-before-effect as a core git++
concept; the bank cites the essays (044/084/108) but no microcosm
measured it. This tick built the minimal mechanical verifier and
battered it: an INTENT is a commit adding intents/<name>.intent
(`paths: ...` / `ops: ...`); an EFFECT is an ordinary commit; the
verifier asks one question — every path the effect touches must sit in
the UNION of paths declared by intent files REACHABLE FROM THE EFFECT
COMMIT, and the touch's op must sit in the declared ops. 15 battery
cells, one honest-ledger round: PASS-1 falsified 4 cells — three
probe-side (F1 ops comma grammar; F2 rubber stamp must rewrite CONTENT
pre-amend, PASS-1 amended the message only; F3 message tokens split on
whitespace so the tie sha is the token AFTER 'intent:'), and one REAL
finding kept and designed around (F4: the amended intent rode the
effect commit's add -A, so the effect diff touched intents/i1.intent —
a path no intent declares — an intent grammar that required the
declaration layer to declare itself would regress infinitely; the
verifier self-covers intents/ by construction) — PASS-2 15/15 HIT, E0
triple byte-identical, rerun-from-committed tree-clean.

- date: 2026-10-24 12:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b228 (subdir of scratch superrepo; fixture/ + out/ rebuilt by probe, gitignored)
- commit: 1eaef0b (short; superrepo poc-b228 subdir) — full sha in scratch repo log
- rerun: /root/scratch/poc-b228/run.sh
- expects: exit 0, "E0: triple byte-identical PASS", "BATTERY 15/15 HIT"
- note: fresh valley — the recent line (b184-b227) has been deep in witness/audit/repair infrastructure; this returns to the standing directive's named concepts. Headline laws: ANCESTRY_IS_THE_CLOCK — only intents reachable from the effect commit bind; an intent object present on a sibling branch reads NO-INTENT (fail-closed) even though its bytes sit in the same object store — presence is not binding, reachability is (graph-first; b091 no-chronology-in-the-nexus at intent layer). THE_VACUOUS_INTENT_IS_GRAMMAR — declaring '.' admits a deeply nested effect ADMIT+VACUOUS; grammar cannot distinguish 'meant the whole repo' from 'was lazy'; vacuity is a grammar property, policy must bound granularity (max paths per intent, no '.'). DELETION_MUST_BE_DECLARED — ops are a dimension of the intent set, not implied by path membership; effect deleting a path whose intent declares ops:modify reads ESCALATE naming OUTSIDE-OP; ops:modify,delete reads ADMIT. THE_DECLARATION_LAYER_IS_SELF_COVERING (F4) — intent files cannot declare themselves without infinite regress; every intent amendment would otherwise be its own undeclared effect, which is exactly the smuggle channel the rubber stamp needs. THE_RUBBER_STAMP_IS_FREE_WITHOUT_A_WITNESS — intent committed {b}, witnessed by a first-seen ledger tick, then content-amended to {a} pre-push: committed-tree verifier reads ADMIT (structure-blind); ledger comparator reads AMENDED-INTENT naming the file. With no witness between the versions the amend is information-theoretically free — no comparator can convict bytes nobody saw (b204 first-contact records arrival, never honesty; b212 c3 revert-is-not-drift at intent layer). ADDITION_AMENDMENT_IS_FORESIGHT — widening by a SECOND intent commit is structure-identical to planning ahead; the ledger records two honest arrivals (b208 the-ledger-records-arrival-not-honesty verbatim at intent layer); only first-seen memory separates foresight from stamping, and only when a tick ran between. THE_MESSAGE_TIE_IS_A_CLAIM — 'intent: <sha>' in the effect message is a claim: ancestor sha prints TIE-OK (redundant, harmless), non-ancestor prints FORGED-TIE as a row and does NOT change the ancestry verdict; the message is narration, ancestry is the fact (049-time-is-narration). COVERAGE_UNIONS_ACROSS_INTENTS — effect binding to intent1{a}+intent2{b} reads ADMIT; partial coverage never launders (intent{a} + effect a+c reads ESCALATE naming ONLY c.txt). Cost: verify ~13-118 ms per effect commit at fixture scale, spawn-bound, flat in intent count (b223 per-op flatness holds at the verifier layer). The wound the series cares about (b227's staged floor guard) is untouched: this PoC is a new valley, no candidate binary. LAWS: ancestry_is_the_clock / the_vacuous_intent_is_grammar / deletion_must_be_declared / the_declaration_layer_is_self_covering / the_rubber_stamp_is_free_without_a_witness / addition_amendment_is_foresight / the_message_tie_is_a_claim / coverage_unions_across_intents. Cost note: the r6-widen cell at 117 ms carries six subprocess spawns in one fixture — the flatness claim is per-verifier-pass, not per-cell.

claims: e0-geometry, r1-admit-set, r2-outside-names, r3-ancestry-clock, r4-vacuous-grammar, r5-delete-is-an-op, r6-rubber-stamp, r7-tie-is-a-claim, r8-union

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

Fixture store (git repo) per cell, probe-driven at pinned
GIT_AUTHOR/COMMITTER_DATE; the verifier is an in-probe function
standing in for a future bin/. 15 cells across 8 rows: r1 honest
baseline (single + set order-free), r2 outside path (pure + mixed), r3
no-intent fail-closed + sibling-branch presence, r4 vacuous root
declaration, r5 deletion op (undeclared + declared), r6 rubber stamp
(structure-blind vs ledger comparator) + widen-by-addition, r7 message
tie (ok + forged), r8 union across intents. Predictions written before
measurement; PASS-1 falsified 4 cells (F1 ops comma grammar, F2 amend
must carry content, F3 tie-token parse, F4 declaration-layer coverage —
the one real finding); corrected and PASS-2 15/15 on all three
pinned-clock runs, diffs clean, rerun-from-committed tree-clean.

## claim: r1-admit-set
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

Honest geometry: intent{a} ancestor, effect touches a -> ADMIT, no
rows, no flags; intent{a,b}, effect touches both in either tree order
-> ADMIT. The path declaration is a set; coverage is order-free and
merge-free (the effect commit is a single commit here — merge-shape
effects ride r8).

## claim: r2-outside-names
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

intent{a}, effect touching c -> ESCALATE with row OUTSIDE c.txt;
effect touching a+c -> ESCALATE with rows naming ONLY c.txt. Covered
paths never launder uncovered ones; the verdict names the harm
(comparator-not-gate, b112 at intent layer).

## claim: r3-ancestry-clock
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

No intents/ ancestor -> NO-INTENT fail-closed (the effect is a row, not
admitted-by-absence). Intent committed on a SIBLING branch, object
present in the same store, unreachable from the effect commit ->
NO-INTENT. Presence in the object store is not binding; reachability
from the audited commit is the only clock (graph-first; b091
no-chronology-in-the-nexus restated: the nexus holds the bytes, the
graph decides what they bind to).

## claim: r4-vacuous-grammar
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

intent declaring paths: . + effect touching deep/nested.txt -> ADMIT +
VACUOUS flag. The flag is the honest maximum: the grammar cannot
distinguish a genuine whole-repo intent from laziness, so vacuity is
surfaced but admitted — policy (max paths per intent / no '.') is the
granularity bound, not the comparator.

## claim: r5-delete-is-an-op
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

Effect deleting a path whose intent declares ops:modify (default) ->
ESCALATE with row OUTSIDE-OP a.txt: path membership does not imply op
membership. ops:modify,delete -> ADMIT. Deletion must be declared like
any other effect on the path.

## claim: r6-rubber-stamp
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

Rubber stamp: intent committed declaring {b}; a first-seen ledger tick
runs (first contact records the {b} bytes); intent content rewritten to
{a} and amended pre-push; effect touching a commits as the amended
intent's child. Committed-tree verifier reads ADMIT with NO flags —
the amendment is structure-invisible (b212 c3 revert-is-not-drift at
intent layer: only first-seen memory remembers). Ledger comparator on
the same commit reads AMENDED-INTENT naming intents/i1.intent. Without
a witness tick between versions the amend is free — no comparator can
convict bytes nobody saw (b204). F4 (the real finding): the amended
intent rode the effect commit's add -A, so the raw effect diff touched
intents/i1.intent — undeclared — and the strict verifier ESCALATEd;
fixed BY DESIGN: intents/ paths are self-covering (the declaration
layer cannot declare itself without infinite regress). Companion cell:
widen-by-addition (intent1{b}, intent2{a}, both ancestors) reads ADMIT
with the ledger showing two honest arrivals — addition is
structure-identical to foresight (b208 verbatim); only arrival memory
between the versions separates planning from stamping.

## claim: r7-tie-is-a-claim
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

Effect message carrying 'intent: <sha>' where sha IS an ancestor ->
TIE-OK flag, verdict unchanged (redundant with ancestry, harmless).
Same message naming a NON-ancestor (orphan commit sharing the tree) ->
FORGED-TIE flag + row 'TIE <sha> not-ancestor', verdict still computed
from ancestry alone (ADMIT stands if the intents cover). The message
tie is a claim; ancestry is the fact; a forged tie is a row, not a
gate (049-time-is-narration; b208 the-ledger-records-arrival-not-
honesty: a tie asserts prior intent, only ancestry proves it).

## claim: r8-union
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b228
commit: 1eaef0b
rerun: /root/scratch/poc-b228/run.sh

Coverage unions across intents: intent1{a} + intent2{b} as separate
ancestor commits, effect touching a+b -> ADMIT. An effect may bind to
the union of every reachable intent; no single intent needs the whole
footprint (the decomposition question — which intent SHOULD own a path
— is policy, not grammar).
