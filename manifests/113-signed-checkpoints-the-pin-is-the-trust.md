# Manifest 113 — poc-b144: signed checkpoints — the pin is the trust

Tick 2026-10-21 13:55+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 6. Manifest 112 built the projection
layer (git++) and ended: detection yes, prevention no; the stable endpoint
is dumb substrate + reader-side scan + separate supervisor attestation,
and the open question was the next fix the essays gesture at — signed
checkpoints, and the regress beneath them: what does the pinned keyring
rest on? This is that probe. The primitives already ship with git:
signed tags, signed commits, verify-tag, verify-commit. The rig: one
bare origin, three ed25519 keys (signer S1, rotation target S2, evil
EV), four verifier personalities (S1-pinned v1, delegation-aware vA,
TOFU tofu, self-sealed selfv), fixed idents/dates. 37 probes, 4 layers.
Answer in one line: signatures deliver integrity relative to a pinned
anchor — and freshness, rotation, fork choice, and revocation are each
the same external-pin problem wearing a new name. The pinned keyring
rests on the verifier's out-of-band state. The pin IS the trust.

Layer 1 (Q1a-h): the checkpoint works, and binds only its snapshot. A
signed annotated tag verifies green against a pinned keyring (Q1a,b);
the tag object binds exactly the tip commit's hash (Q1b); an unsigned
checkpoint is refused (Q1c). But the checkpoint says nothing about what
comes after: main advances with an unsigned commit, the checkpoint
still verifies green, verify-commit fails on the new head and passes
only inside the signed window (Q1d-h). A checkpoint is a snapshot, not
a leash — everything past the pin is convention.

Layer 2 (Q2a-g): the ref under the tag is the weak point. An attacker
with write access but no keys cannot forge a tag — so they don't. They
re-point refs/tags/checkpoint-2 at the OLD checkpoint-1 tag object: a
genuinely signed, validly verifying object (Q2a). A fresh clone verifies
checkpoint-2 GREEN and receives checkpoint-1's content as the current
checkpoint (Q2b,c) — rollback is invisible to first-time readers. The
already-holding client is protected by fetch's default tag scoping:
plain fetch is not merely refusing, it is SILENT about the rolled-back
tag (Q2d); only an explicit `fetch --tags` surfaces "would clobber
existing tag" (Q2g). Detection for everyone else: compare the tag
object hash against one pinned earlier — two views of one ref, both
signatures valid, split only by verifier-side state (Q2e,f).

Layer 3 (Q3a-j): rotation — three paths to a new key, all bottom out
externally. An S2-signed checkpoint simply FAILS for an S1-pinned
verifier — "no public key", not "bad signature" (Q3a). Path A, in-repo
delegation: an S1-signed DELEGATION naming S2's fpr verifies against
the pinned S1, and after importing S2 the new checkpoint verifies (Q3b-d);
an attacker who swaps DELEGATION to their own key, signed by their own
key, is refused — the S1 pin holds (Q3e,f). But the delegation's
authority bottoms out at the S1 pin itself. Path B, TOFU: the first-
contact channel owns the anchor — the mitm repo's EV-signed checkpoint
verifies green once the first-seen key is pinned, and thereafter the
REAL repo fails for that verifier, the true key never having been seen
(Q3g-j). Path C, self-sealed: a repo carrying its own key, its own
delegation, its own checkpoint verifies end-to-end with every
authenticating byte supplied by the repo itself (Q3k-m) — a complete,
green, content-free circle.

Layer 4 (Q4a-e): fork choice and revocation are external knowledge.
Two authentic signed tips coexist — a signature cannot say which
history is the history (Q4a,b). An S2-signed CRL verifies for the
delegation-aware verifier and is meaningless to the TOFU verifier —
revocation is the freshness problem restated: meaningful only relative
to the true delegation head, which is external knowledge (Q4c,d). The
answer file (l4/answer.txt) names what a verifier must hold outside the
repo: root fpr, head tag-object hash, fork choice, delegation head
(Q4e).

claims: the-checkpoint-binds-a-snapshot-and-nothing-past-it, rollback-under-a-valid-tag-is-invisible-to-fresh-readers, rotation-three-paths-all-bottom-outside-the-repo, a-self-sealed-chain-verifies-fully-and-proves-nothing, fork-choice-and-revocation-are-external-knowledge

## claim: the-checkpoint-binds-a-snapshot-and-nothing-past-it
says: A signed annotated checkpoint verifies green against a pinned
keyring and its tag object binds exactly the checkpointed commit's hash
— but it is a snapshot, not a leash. Content past the checkpoint flows
unsigned by default; the checkpoint keeps verifying green while the
branch moves on, and verify-commit passes only inside the signed
window. The guarantee has a horizon: one tag object, one commit.
evidence: poc-b144/run.sh probes Q1a-h — tag -v rc 0 with "Good
signature from"; checkpoint-1^{commit} == signer tip; unsigned
checkpoint-0 refused rc 1; after an unsigned commit pushes to main,
tag -v checkpoint-1 still rc 0 while origin/main != checkpoint-1^{commit};
verify-commit on the new head rc != 0, on the signed commit rc 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b144
commit: c62259a06b2a72a030f457d674ca65aebc352fe0
rerun: bash run.sh  # Q1a-h PASS: snapshot bound; everything past the pin is convention

## claim: rollback-under-a-valid-tag-is-invisible-to-fresh-readers
says: The ref under a tag, not the signature, is the attack surface. An
attacker with write access but no keys re-points refs/tags/checkpoint-2
at the old, genuinely-signed checkpoint-1 tag object; fresh clones
verify GREEN and receive stale content as the current checkpoint.
Already-holding clients are protected by fetch's default tag scoping —
plain fetch never even mentions the rolled-back tag — and explicit
`fetch --tags` surfaces "would clobber existing tag". Only a verifier
holding the tag-object hash from earlier detects the split: two views
of one ref, both signatures valid, separated by verifier-side state.
evidence: poc-b144/run.sh probes Q2a-g — force-push of the old tag
object rc 0; fresh clone tag -v rc 0 with content == checkpoint-1's
commit; plain fetch leaves the ref pinned and is silent about
checkpoint-2; fetch --tags rc != 0 with "would clobber existing tag";
pinned sha != fresh view sha.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b144
commit: c62259a06b2a72a030f457d674ca65aebc352fe0
rerun: bash run.sh  # Q2a-g PASS: rollback invisible to fresh readers; tag scoping is the only shield

## claim: rotation-three-paths-all-bottom-outside-the-repo
says: Key rotation has three familiar paths and all three relocate
trust rather than create it. Delegation (S1 signs a file naming S2)
works and refuses an attacker's re-delegation — but its authority
bottoms out at the same S1 pin. TOFU bottoms out at the first-contact
channel: pin the mitm key and the real repo fails you forever. Neither
path adds a primitive; each names a different place the anchor must
already live.
evidence: poc-b144/run.sh probes Q3a-j — S2-signed checkpoint fails rc
!= 0 with "no public key" for S1-pinned verifier; DELEGATION.sig
verifies against pinned S1 and delegated fpr matches S2; post-import
checkpoint-3 rc 0; EV-signed swap refused rc != 0 with no "Good
signature" learned; tofu empty keyring rc != 0, post-pin mitm
checkpoint rc 0 naming evil, real repo rc != 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b144
commit: c62259a06b2a72a030f457d674ca65aebc352fe0
rerun: bash run.sh  # Q3a-j PASS: delegation, TOFU — three paths, one external bottom

## claim: a-self-sealed-chain-verifies-fully-and-proves-nothing
says: The limiting case makes the regress visible: a repo that carries
its own signer key, its own signed delegation, and its own signed
checkpoint verifies end-to-end — delegation green, checkpoint green —
with every authenticating byte supplied by the repo itself. Internal
consistency is not authenticity. A world that verifies itself proves
nothing about which world you are in.
evidence: poc-b144/run.sh probes Q3k-m — in a fresh verifier home with
only the repo-supplied signer.pub imported, DELEGATION.sig verifies rc
0 and tag -v checkpoint-1 rc 0; the imported key, the delegation, and
the signature all reside in the repo.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b144
commit: c62259a06b2a72a030f457d674ca65aebc352fe0
rerun: bash run.sh  # Q3k-m PASS: self-sealed chain green; consistency without anchor

## claim: fork-choice-and-revocation-are-external-knowledge
says: Two authentic signed tips verify side by side — a signature
cannot say which history is the history. And a signed CRL verifies for
verifiers who know the true delegation head and is meaningless to those
who don't: revocation is the freshness problem restated. Fork choice,
rotation, revocation — every "which one is real" question is answered
outside the signatures. The repo supplies content; the roots live in
the verifier.
evidence: poc-b144/run.sh probes Q4a-e — checkpoint-alt (same S1)
verifies rc 0 alongside checkpoint-1; REVOCATION.sig verifies rc 0 for
the vA home (S1+S2 present) and rc != 0 for the tofu home (S2 unknown);
answer.txt lists the four external values: root fpr, head tag hash,
fork choice, delegation head.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b144
commit: c62259a06b2a72a030f457d674ca65aebc352fe0
rerun: bash run.sh  # Q4a-e PASS: signatures cannot fork-discriminate; revocation restates freshness
