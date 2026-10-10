# Manifest 048 — poc-b79: intent-space (the index)

Tick 2026-10-10 20:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Builds on
046 (nexus is empty), 047 (memory is ref-first: a hash you can
address is not a hash you can keep). Standing directive lists
"intent-before-effect" among the git++ concepts. This tick asks what
the SUBSTRATE's native intent-space — the index — is, and what breaks
when intent is treated as a first-class protocol element.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: intent-is-local-effect-only-transport, intent-is-unversioned, intent-hash-dangles, intent-space-is-lock-serialized, intent-drop-is-silent, commit-is-last-intent-plus-self-asserted-narration

## claim: intent-is-local-effect-only-transport
says: Staged but uncommitted state is invisible to every other
store. Clone/fetch transport effect only; the protocol has no verb
for intent. An intent that exists on only one machine is an intent
that does not exist to the graph.
repo: scratch/poc-b79
commit: ab70fa2
rerun: bash run.sh  # Q1 PASS — second clone still shows committed content

## claim: intent-is-unversioned
says: Restaging overwrites the prior staged blob with no record of
the transition. The overwritten intent remains as bytes in the odb
named by no ref and no index slot — recoverable only via the fsck
side-channel — and there is no log, reflog, or history of the index
anywhere. Intent-transitions are unrecorded by construction.
repo: scratch/poc-b79
commit: ab70fa2
rerun: bash run.sh  # Q2a/b/c PASS — last intent wins, prior intent side-channel only

## claim: intent-hash-dangles
says: `git write-tree` turns the current index into an addressable
hash — intent CAN be hashed — but no ref, HEAD, or ancestry view
names that tree. The intent-hash dangles exactly like the detached
commits of 046/047. Hashing intent does not keep it; pinning is a
separate, exogenous write act (b74).
repo: scratch/poc-b79
commit: ab70fa2
rerun: bash run.sh  # Q3a/b PASS — tree hash answers cat-file, dangles in every view

## claim: intent-space-is-lock-serialized
says: The index is a singleton. Concurrent intent-writes resolve by
index.lock refusal — loud failure, no queue, no merge, no multi-writer
intent composition. Intent-space scales only by serializing; two
bodies cannot stage into one store simultaneously.
repo: scratch/poc-b79
commit: ab70fa2
rerun: bash run.sh  # Q4 PASS — second writer refused on index.lock

## claim: intent-drop-is-silent
says: `git reset` drops staged state with no tombstone: the staged
entry vanishes from ls-files, status reports nothing about the lost
intent, and the staged blob lingers in the odb named by nothing
until gc grace expires. A dropped intent is indistinguishable from
an intent that never existed — from every native view.
repo: scratch/poc-b79
commit: ab70fa2
rerun: bash run.sh  # Q5a/b PASS — blob orphaned, ls-files clean, zero trace

## claim: commit-is-last-intent-plus-self-asserted-narration
says: What ships is the final staged state; every prior intent never
happened in the record. The commit message is the sole intent-fossil,
and it is self-asserted, unverifiable against any record of what was
actually intended. Intent-before-effect, natively, is a blank: the
substrate keeps only the last frame and lets the author narrate it.
repo: scratch/poc-b79
commit: ab70fa2
rerun: bash run.sh  # Q6 PASS — HEAD holds last intent only; narration unanchored
