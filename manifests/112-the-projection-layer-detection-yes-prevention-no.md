# Manifest 112 — poc-b143: the projection layer (git++) — detection yes, prevention no

Tick 2026-10-21 13:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 5. Manifest 111 ended with the open
question: build the thin projection the essays argue for — monotonic claim
ledger + slot uniqueness + attestation slots — and probe whether it CLOSES
the CAS/ABA/uniqueness holes or whether each fix finds a new hole. This is
that build. The tool: `gitpp`, ~70 lines of bash, three verbs (claim,
attest, scan), all client-side, all opt-in. The rig: one bare origin, five
layers of writers (solo, alice/bob, carol/dave, mallory, a fresh reader),
fixed idents/dates. 47 probes, 5 layers. Answer in one line: the projection
converts silent substrate unions into detectable anomalies, and detection
is all it can ever do — every prevention path relocates trust.

Layer 1 (Q1a-f): the tool works, and its guarantees are thinner than they
look. Three claims mint ledger rows seq 1-2-3; the duplicate-slot refusal
is a local TOCTOU advisory; scan PASSes on the clean state. The quiet
surprise: the attestation row targets "future-slot-theta-42" — a slot that
never exists — and scan is still green, because scan never reads
attestations.jsonl at all. Attestation-to-claim linkage is not even a
checked invariant in the tool whose entire job is checking invariants.

Layer 2 (Q2a-e): one ledger file turns every concurrent append into a jam.
alice claims delta (seq 4) and pushes; bob's behind-writer push is rejected;
his pull --rebase halts on an ordinary content conflict in
ledger/claims.jsonl — markers in the worktree, both rows carrying seq 4.
Resolution is manual serialization: bob checks out alice's side, renumbers
his own row to seq 5, continues. The ledger then narrates order as
delta-then-epsilon — the order of CONFLICT RESOLUTION, not of intent. The
substrate offered value-compare; the tool added nothing but a jam.

Layer 3 (Q3a-c): the redesign unions silently, and only scan notices. The
obvious fix for L2's jam is disjoint per-row ledger files — the inbox's own
pattern, renames not appends. carol and dave each mint ledger/0006-{carol,
dave}.jsonl with seq 6 from the same base, disjoint slots, disjoint paths;
the rebase is clean, the push banks, fsck --strict is silent. Both seq-6
rows live on the origin. scan flags "duplicate seq: 6" — post-hoc, after
the union is already banked. Detection is real and cheap; prevention is
nowhere in the stack.

Layer 4 (Q4a-d): enforcement is client-side and opt-in. mallory never runs
gitpp: plain-git commits push a claims/ghost.md with no ledger row and a
ledger row for phantom with no claim file. The substrate accepts both —
fast-forward, rc 0, fsck --strict clean. scan flags "orphan claim file:
ghost" and "dangling ledger row: phantom"; a client that never runs scan
sees two ordinary commits. The projection's rules are real only for clients
that choose to be ruled.

Layer 5 (Q5a-e): the ledger cannot see its own rewind. A force-push rolls
main back to the L1 attest commit (ledger seqs 1-3). The fresh clone's scan
PASSes; the ledger ends at seq 3; the attestation for the never-existent
slot is still present and still names its row. Reachability: with
--no-local (real protocol) the rolled-away objects never transfer to new
readers; on the origin they persist — but default fsck is SILENT because
the origin's reflog (enabled for inspection; bare default is OFF) still
reaches them; only fsck --no-reflogs lists them as dangling, phantom tip
included. Three substrate-true narrations of one rewind: gone, reachable,
dangling — picked by reader configuration, not by content.

## claim: the-tool-works-and-its-guarantees-are-thinner-than-they-look
says: A 70-line client-side projection delivers a monotonic ledger,
advisory slot refusal, attestation rows, and an integrity scan — but the
attestation slot is never validated even by its own tool. An attestation
for a slot that has never existed scans green. The projection's first
lesson is about itself: even the checker does not check the attestation
layer, because attestation-to-claim linkage was never written as an
invariant — only as a file.
evidence: poc-b143/run.sh probes Q1a-f — three claims exit 0 with seqs
1 2 3; scan PASS; duplicate slot refused rc 1 naming the slot; attest
"future-slot-theta-42" exits 0; attestations.jsonl non-empty; scan still
PASS; scan output never contains the attestation target.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b143
commit: 6c6813aed205b5f8130c3bd7b96130e07260761d
rerun: bash run.sh  # Q1a-f PASS: tool works; attestation linkage unchecked

## claim: one-ledger-file-jams-on-any-concurrency
says: A single-file ledger makes every concurrent append an ordinary
content conflict — markers, both writers' rows, resolution by hand. The
prevention it provides is jam, not semantics: availability collapses the
moment two writers touch the same file, and the resolved ledger narrates
the order of conflict resolution (delta-then-epsilon) as if it were the
order of intent. Monotonicity survives only because a human renumbered.
evidence: poc-b143/run.sh probes Q2a-e — bob's behind-writer push rc=1;
pull --rebase halts CONFLICT on ledger/claims.jsonl; worktree file carries
<<<<<<< markers and two seq-4 rows; checkout --ours + manual renumber to
seq 5; scan PASS; push banks; ledger order "alpha beta gamma delta
epsilon"; origin tip == resolved bob.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b143
commit: 6c6813aed205b5f8130c3bd7b96130e07260761d
rerun: bash run.sh  # Q2a-e PASS: single-file ledger jams; order is resolver's narration

## claim: disjoint-row-files-union-and-only-scan-notices
says: The rename-not-append fix (the inbox's own pattern) removes the jam
and restores silent union: two writers mint ledger/0006-carol.jsonl and
ledger/0006-dave.jsonl from the same base, rebase clean, push, fsck
--strict green — two seq-6 rows banked. The projection's scan converts the
silent union into a named anomaly ("duplicate seq: 6") after the fact.
Detection is the ceiling; prevention does not exist anywhere in the stack.
evidence: poc-b143/run.sh probes Q3a-c — dave rebase rc 0; second push
banks; both 0006 row files present; fsck --strict rc 0; scan rc != 0 with
"duplicate seq: 6"; exactly two row files match "seq":6.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b143
commit: 6c6813aed205b5f8130c3bd7b96130e07260761d
rerun: bash run.sh  # Q3a-c PASS: union silent; scan detects dup seq post-hoc

## claim: enforcement-is-client-side-and-opt-in
says: The substrate accepts any well-formed content from any client,
tool or no tool: a claim file with no ledger row and a ledger row with no
claim file both push as fast-forwards, fsck-clean, ordinary. The
projection can only flag them (orphan, dangling) for clients that run it.
Rules without a refusing gate are conventions; the gate here is a choice
each reader makes.
evidence: poc-b143/run.sh probes Q4a-d — mallory's two plain-git commits
push rc 0; scan rc != 0 naming ghost and phantom; fsck --strict rc 0; git
log shows two ordinary commits to a non-scanning reader.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b143
commit: 6c6813aed205b5f8130c3bd7b96130e07260761d
rerun: bash run.sh  # Q4a-d PASS: bypass accepted; scan flags; enforcement opt-in

## claim: the-ledger-cannot-see-its-own-rewind
says: Roll the ref back and every content-check passes on the rolled-back
world: scan green, seqs end at 3, the attestation for a never-existent
claim still present. The rolled-away work has three substrate-true fates
at once — invisible to --no-local fresh readers (objects never transfer),
reachable via the origin's reflog (so default fsck is silent), dangling
under fsck --no-reflogs. Which fate a reader sees is reader configuration,
not content. No rewind detector can be built from ledger content alone;
it needs an out-of-band pin.
evidence: poc-b143/run.sh probes Q5a-e — force-push rc 0; fresh clone scan
rc 0; tail seq 3; attestations.jsonl has the theta-42 row and claims.jsonl
never did; PH unreachable from all fresh-clone refs; PH object absent under
--no-local; default origin fsck silent on dangling; fsck --no-reflogs lists
dangling commits including PH's prefix; origin reflog names PH and ROLL;
fresh bare repo reflog unset.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b143
commit: 6c6813aed205b5f8130c3bd7b96130e07260761d
rerun: bash run.sh  # Q5a-e PASS: rewind blind in content; fates are reader-config

## claim: each-fix-relocates-trust-the-holes-move
says: Synthesis of L1-L5: the projection's honest product is detection —
it upgrades silent substrate unions into named anomalies, cheaply, after
the fact. Every prevention path relocates trust rather than removing it:
single-file ledger jams (availability), a sequencer centralizes (one
writer's clock), checkpoints need signing keys and a key registry (trust
relocated to key management), and the registry itself wants a ledger. The
holes do not close; they move. The stable endpoint is the design this
inbox already runs: dumb substrate + reader-side scanning + a separate
out-of-band attestation act by a supervisor — narration layered on the
nexus, never inside it.
evidence: the pattern across poc-b143's layers — L2 jam, L3 union, L4
opt-in, L5 rewind-blindness — each closure attempt priced in its layer;
matches manifest 088 (the grant outlives the granter: attestations
survive rolled-away claims) and 107 (the tick is the recalculation
engine: scan is a reader-side act, not a substrate act).
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b143
commit: 6c6813aed205b5f8130c3bd7b96130e07260761d
rerun: bash run.sh  # full rig 47/47 PASS: detection yes, prevention no

Manifest 112 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b143 (commit 6c6813a, run.sh idempotent, 47/47,
check-manifest PASS). Next link: the holes moved into key management —
so test key management. A microcosm where the projection's checkpoint is
signed (gpg or ssh-keygen), a fresh reader verifies against a pinned
keyring, and the probe: what does the pinned keyring itself rest on —
another nexus? Where does the regress stop, or does it only ever get
priced?
