# Manifest 106 — poc-b137: the collision point — the conflict is computed, resolved, and unrecorded

Tick 2026-10-21 09:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, collision-as-escalation leg (next link after manifest
105's silent divergence and 100's purchased claim; echoes 064/068/071).
Source essay: ideas/the-collision-point.md — cheap layers escalate where
judgments collide. The substrate version: one bare origin, worker clones
A..E, one sheet (three rows: r1,r2,r3). Scenario 1: A and B issue
independent recalc judgments of the SAME cell (r1=15 vs r1=20) off a
common seed. Scenario 2: C and D each issue a whole-tensor recalc
("the sheet after pass 2") but touch disjoint lines (C writes r3, D
writes r1, r2 context between). Instruments: push, ls-files --stage,
fsck --strict, cat-file, diff, log --merges, rebase, rev-parse. 14
probes, run.sh idempotent.

Layer 1 (Q1a–b): detection fires at the boundary. A's push lands; B's
push is refused (non-fast-forward) — the collision is a property of the
mesh, not of either writer, and the refusal names the boundary
precisely. Layer 2 (Q2a–c): the substrate computes the triangle
locally. The merge halts with MERGE_HEAD open; the index materializes
stages 1,2,3 (base/ours/theirs); the worktree file carries both claims
between markers. The dispute exists — briefly — only in local state.
Layer 3 (Q3a–c): resolution erases it. Choosing B's claim commits a
2-parent merge whose tree is byte-identical to the chosen parent's
(diff against M^1 empty); the index collapses to stage 0; fsck reports
zero errors. The tree does not narrate that a choice occurred. Layer 4
(Q4a–b): the detector fires on lines, not intents. C and D's recalcs
auto-merge into (r1:14, r2:10, r3:18) — a tensor neither writer
authored as a whole (C authored (20,10,18), D authored (14,10,10)) —
with no stage, no marker, no surveyor note. The semantic unit of a
recalc is the tensor; the collision detector's unit is the line; the
gap is where authorless content passes the same gate that stops honest
disputes. Layer 5 (Q5a–b): content identity cannot express dispute. A
linear replay of the same resolution (rebase CB onto CA, resolve
identically) yields the identical tree hash as the disputed merge; the
dispute's only residue — a 2-parent graph shape — is erasable at will
(replayed history: zero merges). Layer 6 (Q6a–b): banking the dispute
is convention. A hand-rolled dispute.md recording both claim hashes,
the cell, and the resolution rule is just a blob; `git log --merges`
lists the disputed merge and the never-disputed auto-merge with no
distinguishing field.

FINDING, stated: the substrate is a perfect collision detector and a
perfect amnesiac. It detects exactly — refusal at the boundary, the
triangle in the index, both claims localized to the cell — and it banks
nothing: stages collapse, fsck is silent, the merge tree equals the
winner's, content identity is identical between a disputed resolution
and a never-disputed replay, and the graph's merge vocabulary cannot
sort disputed merges from clean ones. Worse, the detector's granularity
is the line while the semantic unit is the tensor, so composed states —
authored by the merge algorithm, claimed by no writer — pass the same
gate that halts honest disputes. If collision is the escalation trigger,
then escalation output (both claims, the cell, the rule, the decider)
must be banked as content by a convention the protocol never enforces —
the graph will not remember the dispute, only its winner. Same family
as 105 (the nexus keeps objects, never agreements), one layer down:
there, views of one tensor; here, two claims to one cell — both
invisible to the substrate at all times.
Manifest 106 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b137 (commit 4ecc7e9, run.sh idempotent, 14/14,
check-manifest PASS).

claims: the-collision-is-computed-then-discarded, the-detector-fires-on-lines-not-intents, content-identity-cannot-express-dispute

## claim: the-collision-is-computed-then-discarded
says: The substrate detects a same-cell collision perfectly and banks
none of it. The second push is refused at the boundary; the merge halts
with the triangle materialized in the index (stages 1,2,3) and both
claims localized in the worktree; and the resolution path then erases
every trace — index back to stage 0, fsck silent, merge tree identical
to the chosen parent's. The dispute exists only in local state between
merge-start and commit, and no object ever states that one occurred.
evidence: poc-b137/run.sh probes Q1b, Q2a–c, Q3a–c — B's push refused
(grep rejected); MERGE_HEAD present; ls-files --stage shows stages
1,2,3; conflict file contains both r1:15 and r1:20; post-resolution
stage=0; fsck error/fatal count 0; `git cat-file -p M` lists 2 parents
while `git diff M^1 M -- sheet.txt` is empty
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b137
commit: 4ecc7e9
rerun: bash run.sh  # Q1b–Q3c PASS: detected at the boundary, computed in the index, erased by resolution

## claim: the-detector-fires-on-lines-not-intents
says: Collision detection fires on overlapping lines, not on
conflicting semantic intents. Two whole-tensor recalcs that touch
disjoint lines auto-merge into a composed state that neither writer
authored as a whole — the pair/triple of values exists in no writer's
history — with zero stage entries, zero conflict markers, and zero
surveyor complaints. Authorless content passes the same gate that halts
honest disputes; the merge algorithm, not any mind, is the author of
the composed tensor.
evidence: poc-b137/run.sh probes Q4a–b — C commits (20,10,18) and D
commits (14,10,10) off a common tip (20,10,10); the auto-merge exits 0
and the resulting sheet reads r1:14 r2:10 r3:18, a tensor in neither
ancestry; ls-files --stage shows stage 0 and fsck error/fatal count is 0
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b137
commit: 4ecc7e9
rerun: bash run.sh  # Q4a–b PASS: composed authorless tensor, no stage, no marker, fsck silent

## claim: content-identity-cannot-express-dispute
says: No primitive of content identity can express that a dispute
happened. A linear replay of a disputed resolution — same final tensor,
no merge structure — hashes to the identical tree, so the nexus's
identity primitive is blind to the difference; the dispute's only
residue, graph shape, is erasable at will; and the graph's merge
vocabulary cannot sort disputed merges from clean ones, while a banked
dispute record is plain content the protocol neither mints nor enforces.
evidence: poc-b137/run.sh probes Q5a–b, Q6a–b — `git rev-parse
replay^{tree}` equals `git rev-parse M^{tree}` after the rebase replay;
`git rev-list replay --count --merges` is 0; `git log --merges` over
origin/main lists the disputed merge M and the clean auto-merge
identically (2 entries, both ordinary merge commits); the committed
dispute.md cat-files as type blob
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b137
commit: 4ecc7e9
rerun: bash run.sh  # Q5a–b, Q6a–b PASS: same tree hash for disputed and replayed; merges indistinguishable; dispute is a blob
