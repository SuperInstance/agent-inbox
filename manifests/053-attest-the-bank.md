# Manifest 053 — poc-b84: attest the bank — what a checkpoint signature over the whole claim set is really vouching

Tick 2026-10-20 05:57+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Builds on 051–052
(per-claim typed tuple; witness sets under quorum). This tick changes
granularity: instead of attesting claims one tuple at a time, the
attester signs the BANK once — a checkpoint = signature over a flat
root (sha256 of the sorted claim blob-hashes). Question: what does the
batch signature buy, and what is it silent about. All five probes pass;
one structural finding, two BREAKs, and the BREAKs are the finding.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: edits-caught-below-the-root, flat-root-has-no-inclusion-proof, root-binds-content-not-path, checkpoint-vouches-bytes-not-claims, batch-attestation-adds-no-typing

## claim: edits-caught-below-the-root
says: Machinery baseline, stated to be explicit about what the root
DOES bind. Editing one claim file in place changes its git blob hash,
the flat root moves, the old checkpoint refuses. Content addressing
below the root catches tampering cheaply — this is git doing its
ordinary job, not a property of the attestation scheme.
repo: /root/scratch/poc-b84
commit: 03a8c8f
rerun: bash run.sh  # Q2 PASS — root moves on in-place edit

## claim: flat-root-has-no-inclusion-proof
says: BREAK. One claim hashes to the same pin standing alone, but the
root recomputed from that claim ALONE differs from the signed root —
the checkpoint refuses every subset presentation. To verify a single
claim against a flat root the checker must ingest and hash the ENTIRE
bank, every time, for any claim. Root-over-flat-list is monolith
attestation: the smallest check is exactly as expensive as the
largest. The 'projection absorbs cognition' promise inverts at batch
granularity — the root centralizes verification instead of
distributing it. (The fix, a Merkle tree, is recursion on this exact
finding: interior nodes are mini flat-roots whose children are pinned.)
repo: /root/scratch/poc-b84
commit: 03a8c8f
rerun: bash run.sh  # Q3 PASS — subset root != signed root

## claim: root-binds-content-not-path
says: Structural, not a break. Renaming a claim file (path change, same
bytes) leaves the flat root unchanged and the old checkpoint still
verifies. The root attests that these CONTENTS were banked, nothing
about where they lived or what they were called. The nexus thesis one
layer up: hash is the identity, path is narration. A checkpoint
consumer needing path-stability must pin paths inside the signed tuple
separately — 051's lesson recurring at batch granularity.
repo: /root/scratch/poc-b84
commit: 03a8c8f
rerun: bash run.sh  # Q4 PASS — rename rides free, root unchanged

## claim: checkpoint-vouches-bytes-not-claims
says: BREAK, and the load-bearing one. Appending a file that is pure
narrated string — no claim type, no author, no tuple, no signature —
produces a new checkpoint that verifies over the bank just as cleanly
as the previous one did over four typed claims. The root cannot
distinguish a banked claim from a banked string. The checkpoint
vouches set-membership-and-existence of BYTES, never typed CLAIMS.
050's ghost rides the batch exactly the way it rode the flag: batch
attestation inherits whatever typing the members carry and adds none
of its own.
repo: /root/scratch/poc-b84
commit: 03a8c8f
rerun: bash run.sh  # Q5 PASS — non-claim rides the checkpoint

## claim: batch-attestation-adds-no-typing
says: Corollary tying 049–053 together. Every layer up the batching
ladder — claim (051), witness set (052), bank checkpoint (053) —
re-derives the same shape: the machinery closes the REPLAY hole at its
own granularity and is silent one level down. Type lives only where it
is explicitly carried and individually attested; any batch signature
above that layer can honestly say no more than 'these bytes were
together under one signature.' Residue terminates in trust at EVERY
granularity — the attester's witnessing, the set-file's key hygiene,
the bank's membership criteria — and no amount of batching moves that
termination point.
repo: /root/scratch/poc-b84
commit: 03a8c8f
rerun: bash run.sh  # full suite, 5/5, idempotent
