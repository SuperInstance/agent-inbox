# Manifest 080 — poc-b111: unarguable. The hash is the tortoise; the pairing is reader-side

Tick 2026-10-20 20:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing-list sibling essay: unarguable.md. Its claim: a symbol's real
power is being unarguable — the tortoise next to the rabbit works in
every country because the meaning is in the JUXTAPOSITION, not the
animals; definitions invite argument, juxtapositions end it before it
starts. Model: two tiny repos — demo (2 commits, 2 branches, 1 tag; a
label file revised on a side branch) and independent (fresh genesis,
different author/year/branch, same bytes). Four probes, 4/4, run.sh
idempotent (double run identical). Layer 1 (Q1): definitions are
arguable, verified as storage — "the fast one" on main and "the slow
one" on claim-slow are both well-formed rows, and the question "which
label does the switch ship?" is answered by no byte; the substrate
stores both versions and stays silent while readers argue. Layer 2
(Q2): the hash is unarguable — same content across independent genesis
(different author, year, branch name, repo, zero shared state) lands
on 13fe928c from both sides, and one appended byte lands on 528b19cf;
no negotiation, no debate, content-level agreement below language.
Q2c boundary: blob identity survives independent genesis, commit
identity does not (eea0c0a vs d5695c2) — unarguable stops at the
content layer. Layer 3 (Q3): juxtaposition adjudicates — the diff
displays fast next to slow and "what changed?" is answered by looking;
the ancestor pair answers "which came first?" with the same
immediacy; no debate survives the display. Layer 4 (Q4): THE FINDING.
The substrate can juxtapose ANY pair, unarguably and instantly, but
WHICH pair answers the live question is not in the substrate: both
(main, claim-slow) and (v1.0, main) render mechanically, neither is
preferred by any byte, and the live question — "which way does THE
switch go?" — cites zero rows. Unarguable is a property of the
displayed pair, not of the pairing; selection of the pair is the
arguable step, and it is reader-side. Rhymes with 079 (rightness
reader-side: substrate verifies, cannot recommend), 078 (the snap
lives in the reader), 046 (the nexus is empty): every layer of
"recognition" the essays celebrate relocates one step up out of the
substrate the moment you try to store it.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: definitions-are-arguable-storage-is-silent, hash-is-unarguable-across-genesis, juxtaposition-adjudicates, pairing-is-reader-side

## claim: definitions-are-arguable-storage-is-silent
says: The essay's contrast, made mechanical at smallest scale. A
definition ("the fast one", committed to speed.txt) invites argument:
a counter-definition ("the slow one", claim-slow branch) is equally
well-formed, equally stored, and the substrate's answer to "which
label does the switch ship?" is silence — 2 versions in 2 branches, no
byte adjudicates. Definitions are precisely the class of symbol the
substrate CANNOT make unarguable, because nothing in the format checks
meaning. Whatever gets stored, gets stored whole and argued over later.
repo: /root/scratch/poc-b111
commit: dc68f45
rerun: bash run.sh  # Q1 BREAK — main='the fast one' vs claim-slow='the slow one'; 2 versions equally stored; no byte adjudicates

## claim: hash-is-unarguable-across-genesis
says: The hash is the tortoise next to the rabbit: nobody debates it.
Two repos with independent genesis — different author, year, branch
name, machine state, zero shared history — produce the SAME blob hash
(13fe928c...) for the same bytes; one appended byte produces a
different hash (528b19cf...). Agreement without negotiation, below
language. Boundary (Q2c): the unarguable property stops at the content
layer — blob identity survives genesis, commit identity does not
(eea0c0a vs d5695c2), because history, unlike content, is
circumstance. This is the substrate's only native unarguable, and it
is thinner than it looks.
repo: /root/scratch/poc-b111
commit: dc68f45
rerun: bash run.sh  # Q2 PASS — 13fe928c == 13fe928c across independent genesis; +1 byte -> 528b19cf; Q2c commit identity differs

## claim: juxtaposition-adjudicates
says: The essay's core mechanism, verified raw: the DIFF is the
substrate's tortoise-next-to-rabbit. Put the two versions of
speed.txt side by side and "what changed?" is answered by looking —
the pair (-/+) renders in 2 rows and ends the argument before it
starts. The ancestor relation is the same class of juxtaposition:
"which came first?" answered by merge-base with the immediacy of
pointing. No debate survives the display — when the relation being
asked about is mechanical (difference, ancestry), the juxtaposition
IS the adjudication, exactly as essayed.
repo: /root/scratch/poc-b111
commit: dc68f45
rerun: bash run.sh  # Q3 PASS — diff pair=2 rows; v1.0 ancestor-of claim-slow GOOD; no debate survives the display

## claim: pairing-is-reader-side
says: THE FINDING. Unarguable is a property of the displayed pair, not
of the pairing. The substrate can juxtapose ANY pair — (main,
claim-slow) settles "what did the label-change claim touch?", (v1.0,
main) settles "what did the release change?" — both render
instantly, mechanically, undisputably. But the live question of the
microcosm, "which way does THE switch go?", cites zero rows, and no
byte, ref, or object prefers one pairing over the other. Selection of
the pair is the arguable step, and it is reader-side: the reader
holding the live question picks which juxtaposition settles it.
Same relocation as 079 (substrate verifies constraint, cannot store
rightness), 078 (the beam lives in the reader), 046 (the nexus is
empty): every recognition gesture the essays celebrate is real, and
each one lives one layer above the substrate that displays it.
repo: /root/scratch/poc-b111
commit: dc68f45
rerun: bash run.sh  # Q4 BREAK/FINDING — 2 displayable pairs; live question cited by 0 rows; pairing chosen by the reader holding it
