# Manifest 108 — poc-b139: intent-before-effect is narration — sequencing lives outside the nexus

Tick 2026-10-21 10:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg (next link after 107's
recalculation engine and the standing doc's own checklist:
claiming done in 100, nexus addressing in 103/104, tensor views in
101/105 — intent-before-effect was the last untested primitive).
Source: ideas/git-pp.md / git-plus-plus.md — intent recorded before
effect, the effect bound to the declared intent. The substrate
version: one bare origin, worker clones, a two-line spec file
(`file:` / `content:`) as banked intent, a hand-rolled surveyor
checking what fsck will not — does the effect commit reference the
intent blob hash, and does the implementation match the spec inside
that blob? Instruments: allow-empty commits, amend, hash-object,
cat-file, diff-tree, rev-list, merge-base, fsck --strict, log
--format=%G?. 21 probes, run.sh idempotent.

Layer 1 (Q1a–c): intent-only objects are real. An --allow-empty
commit banks a pure-intent claim — a genuine commit object whose tree
is the empty tree — and it pushes, clones, and passes fsck. The
substrate has no opinion about claims carrying zero effect. Layer 2
(Q2a–c): exactly two intent slots, opposite physics. The message is
welded into the commit object: reword via amend and the intent takes
a new identity while the old one dangles unreachable — message-intent
is not nexus-addressable. The tree file is a blob: same hash across
rewords, pin-able. Layer 3 (Q3a–d): the pin binds nothing. Effect
commits that reference the intent hash and conform (BOUND), conform
without referencing (UNREFERENCED), and reference while violating
(VIOLATED) are all equally valid objects — all three push, fsck is
silent over bound, unreferenced, and violated alike. Layer 4
(Q4a–c): chronology is forgeable. GIT_AUTHOR_DATE/GIT_COMMITTER_DATE
are free variables: an effect dated before the intent it implements
passes fsck, and date-ordered log narrates the inversion. Only parent
edges are order. Layer 5 (Q5a–b): within one commit, intent and effect
are simultaneous — one hash, one timestamp, no within-object sequence.
Ordering costs object boundaries: the sequenced history needed four
commits where a welded repo needed one for the same banked bytes.
Layer 6 (Q6a–b): even the strong binding is opt-in — signature display
defaults off, the unsigned tip reports %G? = N, and fsck certifies
connectivity and structure, never signatures.

FINDING, stated: git++'s "intent-before-effect" is a protocol
property; git stores intent in two slots (message-welded,
tree-addressable) and enforces nothing about either. The pin is
bankable as content; the binding — reference, conformance,
chronology, signature — is not in the substrate on any setting. The
surveyor is the protocol, and the surveyor is an agent outside the
nexus. Same family as 104/105/106/107: the nexus keeps objects, never
agreements — and here, never intentions, never order, never time.
Manifest 108 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b139 (commit 6b65652, run.sh idempotent, 21/21,
check-manifest PASS).

claims: intent-has-two-slots, the-intent-pin-binds-nothing, chronology-is-forgeable, even-the-strong-binding-is-opt-in

## claim: intent-has-two-slots
says: The substrate stores intent in exactly two slots with opposite
physics and enforces nothing about either. The commit message is
welded into the commit object — reword it and the intent takes a new
identity while the old one dangles unreachable, so message-intent is
not nexus-addressable. The tree file is an addressable blob whose hash
is stable across rewords and pin-able by the nexus. Same intent, two
storage physics, zero enforcement.
evidence: poc-b139/run.sh probes Q1a–c, Q2a–c — allow-empty intent
commit is a real commit object with the empty tree; pushes and clones;
amend reword changes the commit hash (H2 != H2R) while rev-parse
HEAD:intent.txt still returns IH; message bytes live inside the commit
object (grep -c 1) while the file intent is a separate blob.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b139
commit: 6b65652
rerun: bash run.sh  # Q1a–c, Q2a–c PASS: pure-intent objects bankable; two slots, no enforcement

## claim: the-intent-pin-binds-nothing
says: Referencing an intent blob hash in an effect commit's message is
narration. An effect that references the hash and conforms to the spec
inside it, an effect that conforms but never references, and an effect
that references the hash while violating the spec are all equally
valid objects — all push clean, fsck is silent over bound,
unreferenced, and violated alike. Only a hand-rolled surveyor outside
the substrate sorts them.
evidence: poc-b139/run.sh probes Q3a–d — surveyor returns BOUND,
UNREFERENCED, VIOLATED across three pushed commits in one history;
git fsck --strict exits 0 over the whole series.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b139
commit: 6b65652
rerun: bash run.sh  # Q3a–d PASS: three effects one gate, fsck silent

## claim: chronology-is-forgeable
says: Author and committer dates are free variables. An effect commit
dated before the intent it claims to implement passes fsck, and
date-ordered log narrates the inversion. The DAG's parent edges are
the only clock the substrate maintains; every timestamp is decoration
the object model never checks.
evidence: poc-b139/run.sh probes Q4a–c — intent committed with
GIT_AUTHOR_DATE 2020-01-02, effect (child) committed with
GIT_AUTHOR_DATE 2020-01-01; log --date=short prints effect first;
rev-list --count HI..HE = 1 and merge-base --is-ancestor HI HE confirm
the DAG holds the true order; fsck --strict exits 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b139
commit: 6b65652
rerun: bash run.sh  # Q4a–c PASS: inverted dates fsck-clean, edges over timestamps

## claim: even-the-strong-binding-is-opt-in
says: The strongest substrate-level intent binding — a signature — is
verified only on request. Signature display defaults off
(log.showSignature unset), an unsigned tip reports %G? = N with no
flag raised anywhere in the pipeline, and fsck — the substrate's one
certifier — checks connectivity and structure, never signatures.
Combined with layers 1–5: no setting of stock git makes intent bind
to effect.
evidence: poc-b139/run.sh probes Q6a–b — git config --get
log.showSignature unset (default false); git log -1 --format=%G?
returns N; git fsck --strict exits 0 on the unsigned history.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b139
commit: 6b65652
rerun: bash run.sh  # Q6a–b PASS: default-off, %G? N, fsck silent
