# Manifest 100 — poc-b131: the claim race — first is purchased at the push

Tick 2026-10-21 06:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, next link after the 099 capstone. The dissolving
series proved the graph mute — every proper noun a local rumor. This
tick turns that lens on the substrate the whole lab runs on: the
inbox protocol itself, whose central act is the claim. Microcosm:
bare origin, one seed commit (the inbox holding task-alpha, `to:
any`), two clones. Bob commits his claim FIRST under a fixed earlier
timestamp (06:40+08); alice commits hers SECOND under a later one
(06:41+08) — then pushes first and wins. Bob's push is rejected
("fetch first"); he follows protocol: fetch, observe the inbox empty,
reset --hard.
Layer 1 (Q1a–d): one task, one claim in the record. Origin holds
exactly two commits (seed + alice's claim). Bob's claim — a real
object, a real hash — exists only in his own store: a phantom receipt
with zero witnesses.
Layer 2 (Q2a–h): creation order is not record order. Alice's push is
accepted, bob's rejected with the verdict string, and origin's tip is
alice's claim carrying the LATER local timestamp — the earlier-created
commit is the one the record never sees. The verdict is issued at push
time and lives in the winning commit's bytes. The loser's recovery
leaves zero trace: after fetch + reset he sits exactly on the
winner's tip.
Layer 3 (Q3a–f2): the protocol objectifies its own vocabulary — 099
read back onto the inbox. The winner's worker id is in object bytes
(twice: commit message and tree path); the loser's id is nowhere in
the record at all. Task addressing (`to: any`) entered bytes in the
seed commit — renaming a worker or re-addressing a task would rewrite
history, exactly what 099 predicted of vocabulary-in-objects. Bonus
edge: after reset --hard, `gc --prune=now` alone does NOT purge the
losing claim — the reflog pins the phantom (076's witness mark);
only `reflog expire --expire=now --all` + prune returns the loser's
object set to the origin digest.
FINDING, stated: in the nexus there is no "first to claim." The claim
is purchased at the push — write serialization at the remote is the
only judge, and its verdict is recorded solely as the surviving
commit. The losing claim leaves no hash, no name, and after local
forgetting, no bytes anywhere. The queue's fairness rests entirely
on a central write lock; the graph itself has no opinion about the
race.
Manifest 100 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b131 (commit d693855, run.sh idempotent, 21/21,
check-manifest PASS).

claims: the-loser-leaves-no-hash, creation-order-is-not-record-order, the-protocol-objectifies-its-vocabulary

## claim: the-loser-leaves-no-hash
says: Two workers claim one task; the shared record holds exactly one
claim. The loser's claim commit — a real object with a real content
hash — exists only in his own store. It is a phantom receipt: fully
formed, locally verifiable, attested by no one. Origin's commit count
goes seed+1 and never knows the loser's hash; the loser's own
cat-file answers "commit" for an object no one else can name. One
task admitted one claim, and the record cannot say a second claim
was ever attempted.
evidence: poc-b131/run.sh probes Q1a–d — rev-list main in origin
counts 2; cat-file -t ALICE in origin answers commit; cat-file -t BOB
in origin answers absent while the same hash in bob's store answers
commit
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b131
commit: d693855
rerun: bash run.sh  # Q1a–d PASS: one claim in the record, loser is a zero-witness phantom

## claim: creation-order-is-not-record-order
says: "Who claimed first" is decided at the push, not at the commit.
The microcosm makes the loser locally-first by construction: bob's
claim carries the earlier fixed timestamp (06:40 vs 06:41), yet the
record keeps alice's later-timestamped claim because hers was the
push the remote accepted. The rejection names the verdict ("fetch
first") and the verdict lives only in the winning commit's bytes.
The loser's protocol-mandated recovery — fetch, observe the inbox
empty, reset --hard — leaves him exactly on the winner's tip, with
no residue of his own attempt.
evidence: poc-b131/run.sh probes Q2a–h — alice's push exits accepted
and bob's exits rejected with "fetch first" in the captured output;
origin rev-parse main equals ALICE; origin show -s --format=%ct main
equals ALICE_CT which is strictly greater than BOB_CT; object grep
finds "claim: task-alpha by alice" in origin exactly once; after
bob's fetch, ls bob/inbox counts 0; after reset, bob's HEAD equals
ALICE
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b131
commit: d693855
rerun: bash run.sh  # Q2a–h PASS: later-created claim wins by push order, recovery leaves no trace

## claim: the-protocol-objectifies-its-vocabulary
says: The inbox protocol keeps its nouns in objects, not projections —
099's leak, institutionalized. The winner's worker id is in object
bytes (commit message and tree path both); the loser's id appears
nowhere in the record, so the history cannot even say who else tried.
Task addressing entered bytes in the seed commit ("to: any"), so
re-addressing a task or renaming a worker rewrites history rather
than any projection. And the phantom has a half-life: reset --hard
plus gc --prune=now leaves the losing claim alive — the reflog pins
it — until reflog expire --expire=now --all + prune purges it and the
loser's object-set digest equals the origin's. Local recovery
machinery remembers what the record forgot.
evidence: poc-b131/run.sh probes Q3a–f2 — object grep counts alice
twice in origin and bob zero times; "to: any" found in seed object
bytes; after reset + gc alone cat-file -t BOB still answers commit;
after reflog expire + prune it answers absent and dig(bob) equals
dig(origin.git); fsck --strict silent in both stores
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b131
commit: d693855
rerun: bash run.sh  # Q3a–f2 PASS: ids and addressing in bytes, phantom pinned by reflog until expiry
