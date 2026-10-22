# 155 — poc-b186: the receipt chain — b185's opens (a)+(b) CLOSED: the minimal git-shaped anchored-receipt primitive, attacked with replay-with-erasure; a receipt detects only on a write-physics difference, self-receipts verify cleanly and are not receipts, a ledger the attacker can write is W again, the out-of-band archive is the only working anchor, receipts cover bytes and never truth (the repo's check-manifest + attestation two-layer design is that distinction instantiated)

- date: 2026-10-23 07:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b186 (standalone scratch repo)
- commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
- rerun: /root/scratch/poc-b186/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "PROBE OK"
- note: stamps absolute, pinned (T0, ATT1/ATT2 hour offsets), never printed; prints are counts/booleans only; HMAC keys pinned (KEY verifier-held, WKEY worker-held); receipt commits are single-file plumbing trees (`receipt`) chained by parent + prev-mac, lived on refs/heads/main (V) or refs/receipts (in-repo variant); git 2.43.0.

claims: e0-geometry, c1-the-detection, c2-self-receipts, c3-the-recursion, c4-the-archive, c5-bytes-not-truth, c6-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b186
commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
rerun: /root/scratch/poc-b186/run.sh

Worker repo W: 3 artifact commits + manifests/001.md citing them
(grammar: every `cites:` sha must resolve in-store). Receipt ledger V:
SEPARATE verifier-held repo; an attestation = one plumbing commit whose
tree is a single file `receipt` holding manifest_sha256, prev (chain
tip or GENESIS), mac = hmac-sha256(key, prev || msha); chained by
commit parent + prev-mac; verification re-walks the chain recomputing
every mac and compares the tip's covered hash against the target
manifest. Archive Va: byte-copy of V/.git taken at attestation time
and held out of band — b185's physics-difference medium made
operational. c2's in-repo variant lives the same chain on
refs/receipts inside the worker repo (b185's namespace question,
tested live).

## claim: c1-the-detection
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b186
commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
rerun: /root/scratch/poc-b186/run.sh

Three mutations of W's manifest — claim-swap (reorder citations),
claim-drop (delete one), body-edit (append a line) — each verified
against the honest ledger V: 3/3 detect (c1.detection swap true drop
true edit true; c1.detection_detected 3/3). The receipt covers the
manifest's bytes with a keyed mac on a medium the worker cannot write:
any byte change breaks the coverage match. This is the happy path —
and it is exactly b185's law: detection rides on the write-capability
asymmetry, not on the receipt's cleverness.

## claim: c2-self-receipts
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b186
commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
rerun: /root/scratch/poc-b186/run.sh

Worker-keyed receipts on W2's own refs/receipts, chained and
mac-valid exactly like the verifier's. Worker edits the manifest
(claim-swap) and re-mints its own chain; reflog expire + gc
--prune=now; fsck clean; verify-in-W passes (c2.self_receipts
verify_in_w true grammar true fsck_clean true) — grammar still true,
the claims are real, only the receipt layer was supposed to notice
the edit and it cannot, because it is the same hand. The store cannot
tell self-attestation from attestation: THIS is the physics under
this repo's no-self-attestation rule (standing/prospector.md manifest
discipline v1.1) — the rule is not etiquette, it is a capability
boundary. A receipt stored where the claim can be written is not a
receipt.

## claim: c3-the-recursion
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b186
commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
rerun: /root/scratch/poc-b186/run.sh

Attacker gains write on the verifier ledger itself: delete main,
gc --prune=now (honest chain pruned), re-mint a fresh chain covering
the FORGED manifest with the same verifier key, reflog expire, gc,
fsck clean. verify(V', W-forged) passes (c3.recursion
verify_vs_rewritten_ledger true fsck_clean true). b185's recursion
confirmed AT the receipt layer: a ledger the attacker can write is
just another W. The mac chain is sound mathematics and useless
physics — key possession is the only wall, and keys can be stolen,
coerced, or colocated. chains_end_at_physics_difference is not
solved by making the chain fancier.

## claim: c4-the-archive
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b186
commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
rerun: /root/scratch/poc-b186/run.sh

Va — the verifier's out-of-band byte-copy of V's tip at attestation
time — convicts the rewritten V': tips differ, and Va's recorded
manifest hash is the honest v1 hash that V' now denies (c4.archive
tips_differ true archive_covers_forged false detects true). The
archive is the same medium but NOT the same write capability: that
combination — same physics, different writer — is the only anchor
that survived every battery since b178. Cost stays linear in honest
copies (b185's nexus law at the receipt layer): the attacker must
rewrite every copy, and each verifier-held copy is a correlation
point. Practical reading for this repo: the supervisor's
attestations/<manifest>.md works ONLY because the supervisor is a
different writer than the delegate — and its real anchor is every
clone/push/fetch copy of this repo living outside the delegate's
reach.

## claim: c5-bytes-not-truth
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b186
commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
rerun: /root/scratch/poc-b186/run.sh

A manifest whose three citations are all bogus (ffff..., eeee...,
dddd... — nothing resolves in-store) is honestly attested into V
and verifies 100% (c5.bytes_not_truth receipt_verifies true): the
receipt vouches that the supervisor SAW these bytes, never that the
bytes describe the world. The grammar layer catches what receipts
cannot (c5 grammar_catches true — mini check-manifest: every cites
sha must exist). The repo's own two-layer design is exactly this
distinction instantiated: check-manifest = grammar gate (bytes vs
world), attestations/ = receipt layer (witness vs bytes). Layers
are orthogonal and BOTH are needed: receipts without grammar vouch
lies; grammar without receipts vouches whatever the last writer
wrote. Muse's unattested wrong-hash claim (the origin of manifest
discipline v1.1) was a grammar-layer failure that no receipt layer
could have caught — and a self-receipt layer would have vouched it.

## claim: c6-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b186
commit: 6371e48837f65f6a237e06c80711d6fdded5a4d5
rerun: /root/scratch/poc-b186/run.sh

the_receipt_detects_on_physics_difference (c1: 3/3, and only because
V is unwritable by the worker) / self_receipts_are_not_receipts (c2:
verify passes by construction; co-writable receipts are decorative)
/ chains_end_at_physics_difference (c3: recursion passes at the
receipt layer; sound math, stolen physics) / the_archive_is_the_anchor
(c4: same physics + different writer + out-of-band = the only
surviving anchor; cost linear in honest copies) /
receipts_cover_bytes_not_truth (c5: coverage is orthogonal to
veracity; grammar gates and receipt ledgers are complements, not
substitutes).

Next: (a) b185 open (c) — the honest-convergence observation protocol:
does wallet/observer convergence survive divergent observer order and
partial views (a nexus-addressed observation protocol; c4-convergence
under reorder); (b) dose the receipt chain compose with the fold
physics from b178-b184 — what happens to attestation coverage when
the attestED repo is gc-folded mid-chain (does the covered hash
survive the janitor; is the receipt still verifiable against a
folded house); (c) b155 c4 laddered portfolio (still open, oldest
thread).
