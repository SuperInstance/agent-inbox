# Manifest 107 — poc-b138: the tick is the recalculation engine — reactivity lives outside the nexus

Tick 2026-10-21 10:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-plus-plus leg (next link after 106's collision
amnesia and 105's silent view divergence). Source essay:
ideas/git-plus-plus.md — "put the calculator in the spreadsheet, make
everything a pointer... the tick should be the recalculation engine.
Nothing polls blindly; everything recomputes from the pointers."
The substrate version: one bare origin, worker clones, one source cell
(state.md) and derived cells (derived.md, derived2.md, plus two
pointing-convention probes). A hand-rolled surveyor checks the reactive
invariant ("every derived cell reflects the source at the named pin,
and/or at the tip"). Instruments: push, clone, fsck --strict, cat-file,
show, diff, write-tree, rev-list, hash-object. 17 probes, run.sh
idempotent.

Layer 1 (Q1a–c): the pointer is bytes. After state moves 10→11, the
derived cell still names the old value and old source hash — and is
still CONSISTENT with its own pin; the cell argues not guilty. No dirty
flag exists anywhere in the object db. fsck --strict silent. Layer 2
(Q2a–c): nothing recomputes, and no mechanism arrives with the data. A
fresh clone inherits the staleness verbatim; no hook travels (hooks are
not objects); every cell is just a blob — nothing executable lives in
the db. Layer 3 (Q3a–c): the tick recomputes and the sheet heals — but
the causal edge source→derived exists only in the commit message, and a
scratch-built repo with no recompute at all lands on the byte-identical
tree. Content identity certifies bytes, never causality. Layer 4
(Q4a–c): no cross-cell transaction. A tick that updates the first
watching cell and crashes before the second leaves a mixed-epoch sheet:
cell 1 consistent with tip, cell 2 consistent with its own pin. Both
true, sheet false; fsck silent. Layer 5 (Q5a–c): hash-pin vs ref-pin —
one blob shape. `source: <hash>` is a frozen claim that stays
byte-valid forever; `source: main` silently tracks the moving ref with
zero byte changes to the cell. Both are indistinguishable blobs; the
substrate cannot tell a timeless pin from a read-time one. Layer 6
(Q6a–b): chronology is narration. The whole five-cell sheet,
scratch-built in one commit, hashes to the identical tree as the
10-commit causal history. The dependency graph is storable as content;
it is never enforced as structure.

FINDING, stated: git++'s reactive substrate is a layer git can STORE
but cannot ENFORCE. Pointers don't propagate, no recompute fires, no
transaction spans cells, no dirty flag exists, and the causal edge must
be banked as content (manifests) and surveyed by an external agent. The
tick — an agent outside the nexus — is the recalculation engine, and
its correctness lives in convention alone. Self-referential corollary:
this very inbox-hook is that engine for the agent-inbox sheet; the
ledger line it writes is the causal edge, banked as content because the
graph will not. Same family as 104/105/106 — the nexus keeps objects,
never agreements, never dependencies, never recomputes.
Manifest 107 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b138 (commit cb31820, run.sh idempotent, 17/17,
check-manifest PASS).

claims: the-pointer-is-bytes, reactivity-does-not-propagate, the-causal-edge-is-narration, the-reactive-invariant-is-not-bankable

## claim: the-pointer-is-bytes
says: A derived cell naming `source: <hash>` is inert bytes. After the
source cell changes, the derived cell still names the old value and old
hash, remains byte-identical, and is still consistent with its own pin —
the cell argues not guilty while the sheet lies. No dirty flag exists
in the object db; staleness is not a substrate error.
evidence: poc-b138/run.sh probes Q1a–c — state 10→11 committed+pushed;
derived still reads value:20 naming H1; surveyor pin-mode returns
CONSISTENT for the stale cell; tip-mode returns INCONSISTENT; fsck
--strict exits 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b138
commit: cb31820
rerun: bash run.sh  # Q1a–c PASS: stale vs tip, consistent vs own pin, fsck silent

## claim: reactivity-does-not-propagate
says: No recompute mechanism travels with the data. A fresh clone
inherits staleness verbatim; hooks (the only substrate-level trigger)
are not objects and do not arrive; every cell in the object db is a
blob, and nothing executable lives in the db. The reactive layer cannot
be shipped inside the repo it reacts to.
evidence: poc-b138/run.sh probes Q2a–c — fresh clone W2 surveyor
tip-mode INCONSISTENT; W2/.git/hooks contains only *.sample files;
cat-file --batch-check over every staged object hash returns only
'blob'.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b138
commit: cb31820
rerun: bash run.sh  # Q2a–c PASS: staleness cloned, no hooks, blobs only

## claim: the-causal-edge-is-narration
says: The edge 'derived computed FROM source@X' exists only in commit
message text. A repo scratch-built from the final file contents — with
no recompute step, no source history, one commit — produces the
byte-identical tree hash as the 10-commit causal history. Content
identity certifies bytes, never causality; the graph stores no
dependency structure.
evidence: poc-b138/run.sh probes Q3b–c, Q6a–b — H2D message contains
'recompute'; freshbuild repo FB3 tree == H2D tree; FB6 (five files, one
commit) tree == H5 tree; rev-list counts 1 vs 10 for identical content.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b138
commit: cb31820
rerun: bash run.sh  # Q3b–c, Q6a–b PASS: message-only edge, tree collision across histories

## claim: the-reactive-invariant-is-not-bankable
says: No transaction spans cells. A tick that updates the first
watching cell and halts before the second leaves a mixed-epoch sheet —
cell 1 consistent with tip, cell 2 consistent with its own pin — where
each cell is locally true and the sheet is false; fsck is silent.
Worse, two pinning conventions share one blob shape: a hash-pin is a
frozen claim that stays byte-valid forever, a ref-pin silently tracks
the moving ref with zero byte changes, and the substrate cannot sort
one from the other. The invariant 'all derived cells reflect the
source' is not expressible in substrate terms; only a hand-rolled
surveyor sees it.
evidence: poc-b138/run.sh probes Q4a–c, Q5a–c — after simulated crash,
derived.md surveyor tip=CONSISTENT while derived2.md tip=INCONSISTENT
and pin=CONSISTENT; fsck exits 0; after state 13→14, diff HP..main on
derived_ref.md empty while main:state.md reads 14; cat-file -t returns
blob for both pin files; git show H4:state.md still reads 13.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b138
commit: cb31820
rerun: bash run.sh  # Q4a–c, Q5a–c PASS: mixed-epoch sheet fsck-clean, pin conventions indistinguishable
