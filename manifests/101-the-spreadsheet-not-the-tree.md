# Manifest 101 — poc-b132: the spreadsheet, not the tree — row identity is purchased from similarity

Tick 2026-10-21 07:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, next link after 100. The dissolving series (093–099)
proved every proper noun a local rumor; 100 showed the claim itself
is purchased at the push. This tick tests the positive vision the
essays keep gesturing at: git.pp as "the spreadsheet, not the tree" —
a tensor projected onto the graph, cognition absorbed by the
projection so bodies can stay simple. Microcosm: one sheet, four
rows, each row a 3-byte file.
Layer 1 (Q1a–b): arrival order is not row order. Two sheets built in
reversed insertion orders hash to the identical tree, and their
recursive listings are byte-identical. The sheet sorts itself; the
tree never saw your hands. This part of the vision is real.
Layer 2 (Q2a–c): a pure move is always caught. Rename the 3-byte row
without touching content and the diff reports exactly one change,
R100, size-independent (exact rename matches by blob hash). --follow
traces the row through the move, two commits deep.
Layer 3 (Q3a–e2): a move+edit loses the row. Rename detection is
content similarity — a budget. Move the row and edit it in the same
breath and the sheet reports a stranger: one delete, one add, no
rename line. --follow sees only the birth commit; the lineage is
gone. Worse, the sheet cannot even ask — --follow takes exactly one
pathspec and refuses ("exactly one pathspec"), so "where did row r3
go?" is unaskable without already knowing the answer. The illusion
breaks precisely where the spreadsheet is smallest: a cell-sized row
has no similarity to spend.
Layer 4 (Q4a–d): the dead blob is the correlation point. What
survives the identity loss is the old row's hash. --find-object names
both the birth commit and the death commit of the dead blob, drawing
the exact line every rendered view lost — and the live blob names
only its own birth, so the line is drawn entirely by the dead. The
nexus recovers the row, but only as archaeology: no default rendering
surfaces --find-object. The recovery exists in the object db, not in
any view the sheet projects of itself.
FINDING, stated: the tree has no row identity — a row is bytes at a
path, and the sheet's only continuity detector is similarity, a
content budget that small rows cannot pay. Identity was never in the
tree; where it survives at all it survives as dead-object hash
correlation, recoverable by nexus addressing but invisible to every
projection. "The spreadsheet, not the tree" is achievable only if the
projection itself owns row keys (key-hashed addressing, per 099's
vocabulary lesson) — handed to similarity, the spreadsheet lies
exactly where it is smallest.
Manifest 101 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b132 (commit 929d323, run.sh idempotent, 16/16,
check-manifest PASS).

claims: arrival-order-is-not-row-order, row-identity-is-purchased-from-similarity, the-dead-blob-is-the-correlation-point

## claim: arrival-order-is-not-row-order
says: The tree's row order is canonical and independent of arrival
order. Two sheets whose rows are created in exactly reversed orders
hash to the identical tree object, and their recursive listings are
byte-identical. Whatever order cognition inserts rows in, the
projection sorts them; the substrate keeps one sheet, not a history
of how it was built.
evidence: poc-b132/run.sh probes Q1a–b — write-tree of order-a
equals write-tree of order-b despite reversed creation order; the
two ls-tree -r --name-only listings compare byte-identical
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b132
commit: 929d323
rerun: bash run.sh  # Q1a–b PASS: reversed arrival, identical tree, canonical row order

## claim: row-identity-is-purchased-from-similarity
says: The tree stores no row identity; continuity across a rename is
inferred, and the inference is priced in content similarity. A pure
move of even a 3-byte row is caught exactly (R100, one change, hash-
matched, size-independent) and --follow traces it. But a move+edit
in a single breath exceeds what similarity can buy at that size: the
sheet reports one delete and one add, no rename line, and --follow
sees only the birth commit. The sheet also cannot ask the question
globally: --follow refuses more than one pathspec, so tracing all
rows is unaskable. Row identity is not a substrate property — it is
a heuristic purchase, and small rows cannot pay.
evidence: poc-b132/run.sh probes Q2a–c and Q3a–e2 — pure move
yields exactly one R100 line; move+edit yields one D and one A line
and zero R lines; --follow on the moved file counts one commit; the
two-path follow exits non-zero naming "exactly one pathspec"
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b132
commit: 929d323
rerun: bash run.sh  # Q2a–c, Q3a–e2 PASS: pure move caught, move+edit orphaned, multi-path unaskable

## claim: the-dead-blob-is-the-correlation-point
says: What survives the identity loss is the dead row's blob hash.
The object database still holds the row's old bytes, and
--find-object on that hash names both the birth commit and the death
commit — recovering the exact lineage every rendered view lost. The
live blob (the moved row's new bytes) names only its own birth, so
the recovered line is drawn entirely by the dead. Nexus addressing
can answer "where did row r3 go" — but only as archaeology against
raw objects, never as a view the sheet projects of itself.
evidence: poc-b132/run.sh probes Q4a–d — log --find-object of the
pre-move blob lists at least two commits including HEAD~2 (birth)
and HEAD (death); the same query on the post-move blob lists exactly
one (birth only); fsck --strict is silent
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b132
commit: 929d323
rerun: bash run.sh  # Q4a–d PASS: dead blob names birth and death, live blob names birth only
