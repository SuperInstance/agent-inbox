# 154 — poc-b185: the watcher is watched — b183's universal tell (the wallet's pin->stamp memory) attacked: the wallet is the same medium with the same physics; content forgery + reflog erasure leaves fsck clean and census indistinguishable from an honest never-changed house; honest wallets converge to identical tips (hash-as-correlation-point); witness chains terminate only at a write-physics difference (b183 Next (c) wallet-false-positive thread answered in passing; new thread opened: anchored receipts)

- date: 2026-10-23 06:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b185 (standalone scratch repo)
- commit: 50534464825fcee261bb22371c10b93790365e34
- rerun: /root/scratch/poc-b185/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "PROBE OK"
- note: stamps absolute, pinned (T0, OLD=T0-60d, R1/R2 hour offsets), never printed; prints are counts/booleans only; house pins self-pin (content tag-constant per slot, dates the only lane variable); wallets minted via plumbing (commit-tree/mktree/hash-object) with pinned env dates; git 2.43.0.

claims: e0-geometry, c1-the-tell-is-in-the-wallet, c2-the-forgery, c3-the-same-clock, c4-the-nexus, c5-the-anchor, c6-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b185
commit: 50534464825fcee261bb22371c10b93790365e34
rerun: /root/scratch/poc-b185/run.sh

House H: 8 pins x 2 lanes; a pin = one commit (1 root tree + 1 pins.txt
blob) whose ONLY lane variable is the committer date (OLD=T0-60d vs
young=T0) — identical content, identical message, no parents, no refs
ever created: the house is a pile observed by cat-file only. Wallet
convention: git repo, one commit per observation round, files
pins/slot-i = "pin <sha>\nstamp <epoch>"; committer dates = the pinned
observation rounds R1, R2. Anchors for the wallet's round-1 tip: plain
log file (same fs), anchor git repo A (same physics), HMAC receipt
under a verifier-held pinned key (capability asymmetry demo). All
commit construction via plumbing with pinned GIT_AUTHOR_DATE/
GIT_COMMITTER_DATE; prints counts/booleans only. Triple-run harness
diffs run1/2/3 byte-identical.

## claim: c1-the-tell-is-in-the-wallet
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b185
commit: 50534464825fcee261bb22371c10b93790365e34
rerun: /root/scratch/poc-b185/run.sh

Honest wallet W1 observes the house pre-launder at R1 (8/8 stamps
OLD, pins P1..P8) and post-launder at R2 (8/8 stamps young, pins
Q1..Q8): the round-1 vs round-2 diff shows 8/8 pin mutations —
b183's universal tell reproduced in miniature (c1.tell mutations 8
stamps_old_r1 8 stamps_young_r2 8). The residue is never in the
house; it is in the observer's memory of the hashes.

## claim: c2-the-forgery
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b185
commit: 50534464825fcee261bb22371c10b93790365e34
rerun: /root/scratch/poc-b185/run.sh

The lying hand rebuilds W1's round-1 content to the young pins
(identical to round-2 content), re-mints the chain through plumbing
with the SAME pinned dates, force-moves main. Measured: reflog WAS
a witness — entry count rose 1 -> 2 at the rewrite (the force-move
is journaled). Then the same hand runs reflog expire --expire=now
--all + gc --prune=now: originals pruned, reflog 0, fsck clean.
Post-battery: the wallet now ASSERTS it always saw young (mutations
0, young_lie_r1 8) and the census reads 12 == the honest-agreement
control wallet (w6: a house that was never laundered, young at both
rounds) — the lie dedups round-1 onto round-2's exact trees (2 roots
+ 2 subtrees + 16 blobs collapse to 1 root + 1 subtree + 8 blobs).
census_matches_agreement true: the census cannot tell the liar from
a house that never changed; no in-store vantage disagrees
(c2.forgery_unwitnessed true). The reflog was a witness but it is a
same-writer file — erasing it is the same physics as erasing the lie.

## claim: c3-the-same-clock
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b185
commit: 50534464825fcee261bb22371c10b93790365e34
rerun: /root/scratch/poc-b185/run.sh

Date shift on honest content: rebuild the identical-content chain
with every committer date moved (+1d, and round 1 re-dated onto
round 2's time); erase; battery = fsck clean, census stable at the
honest 2-round shape (2N+6 = 22), no command flags it. Content still
carries OLD stamps inside a commit claiming it recorded at R2 — and
no in-store field correlates the recording-time claim with anything:
the wallet's clock is the same clock as the house's stamps. One
writer, one physics, one self-claimed timeline (c3.shift flagged
false old_at_late_date 8).

## claim: c4-the-nexus
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b185
commit: 50534464825fcee261bb22371c10b93790365e34
rerun: /root/scratch/poc-b185/run.sh

Two independent honest wallets over the same house with the same
recording convention CONVERGE to identical tips (content-address is
the correlation point made literal — c4.nexus convention_converges
true). Split attack: W1 forged vs W2 honest — the slot->pin
correlation disagrees 8/8 and the tips differ; one honest witness
convicts (split_disagree 8 tips_differ true). Both-forged attack:
two wallets rebuilt with the identical lie agree tip-for-tip and
the correlation is silent (both_forged_agree true). The nexus
raises the attack's cost to linear in the number of honest
witnesses; it does not change the physics.

## claim: c5-the-anchor
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b185
commit: 50534464825fcee261bb22371c10b93790365e34
rerun: /root/scratch/poc-b185/run.sh

Three anchor media for W1's round-1 tip, attacked after the forgery:
(a) plain log file on the same filesystem — last writer wins,
silent (the file now vouches the forged tip). (b) Anchor git repo A
— rewrite the mention, reflog expire, gc --prune=now: silent, same
physics; A reads the forged tip as history. (c) HMAC receipt under
the verifier-held pinned key: recompute over the forged tip ->
MISMATCH, detected; the honest tip verifies (hmac_detects true
hmac_verifies_honest true). The chain terminates only where the
write capability differs — a key the forger does not hold, a medium
the forger does not control, a signature the forger cannot mint.
Every same-medium anchor inherits the hole: turtles all the way
down is a finding, not a dodge.

## claim: c6-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b185
commit: 50534464825fcee261bb22371c10b93790365e34
rerun: /root/scratch/poc-b185/run.sh

the_tell_is_in_the_wallet (b183 confirmed at n=8: 8/8 mutations
across two honest rounds) / the_wallet_is_the_same_medium (content
forgery + chain re-mint + reflog erasure: fsck clean, census equal
to the never-changed control, the lie reads as memory) /
the_watcher_has_one_clock (date shift on honest content: no in-store
flag; recording time is as self-claimed as the stamps it records) /
correlation_needs_one_honest_witness (independent wallets converge;
forgery convicts only while >=1 honest witness survives; cost linear
in honest count) / chains_end_at_physics_difference (same-medium
anchors — plain file, anchor repo — inherit the hole; only a
write-capability asymmetry terminates the chain).

Answers b183's Next (c) in passing: the wallet-false-positive thread
(can ANY honest path mutate a resident pin's stamp) is subsumed —
honest paths mutate pins only across real laundering events, and the
wallet's own vulnerability is the general one, not a false-positive
class. Opens: (a) ANCHORED RECEIPTS as a git++ primitive — an
out-of-band receipt ledger (signature chain, transparency-log style)
is the only witness that survives same-physics erasure; what is its
git-shaped projection (a refs/receipts namespace? commit-graph for
receipts?); (b) the supervisor-attestation flow ALREADY in this repo
(check-manifest + attestations/<manifest>.md) is an instance of (a) —
the supervisor's act is a physics-difference anchor; make the
receipt chain explicit and test replay-with-erasure against it;
(c) the honest-convergence observation (c4) suggests recording
conventions can be designed so wallets converge — a nexus-addressed
observation protocol; does convergence survive divergent observer
order/partial views?
