# 158 — poc-b189: the self-wound clock — b188's EPOCH check clocks against the manifest's SELF-DECLARED date; the closure is real but its clock is woundable by the claim's own author: three in-store clocks (C_m self-date, C_repo arrival-commit %ct, C_att supervisor attestation) plus the b186 archive anchor, run as a 7-row battery × 5 checks — EPOCH stays blind exactly where b188 left it (t2/t4 pass), DIVERGE convicts the naive launderer (claimed 2035 vs witnessed 2026 arrival), CONSENSUS convicts the double-wound (foreign 2026 activity + 30d recency slack), the COMPLETE wound (every commit incl. foreign re-dated 2035, reflog expired, gc) is silent in-store with fsck clean — yet the first honest attestation convicts it (attestation_is_post_facto), and the worker's counter of re-minting the supervisor's attestation date passes every in-repo check and is convicted only by the out-of-band byte copy: 35/35 cells measured-as-predicted, laws banked, the floor stays grammar-shaped

- date: 2026-10-23 08:50 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b189 (subdir of scratch superrepo; fixture/ rebuilt by run.sh, gitignored)
- commit: 4733083129f905e876bab644c8f6389e3c06dcf9
- rerun: /root/scratch/poc-b189/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "PROBE OK", "PREDICTIONS: 35/35 cells measured-as-predicted", matrix rows t1 all-PASS, t2/t4 DIVERGE+CONSENSUS+ATTEST FLAG, t3 EPOCH FLAG, t5 ARCHIVE FLAG with fsck clean, t6b ARCHIVE FLAG with ATTEST PASS
- note: fixture clock pinned (2026-10-20..23 honest window; 2030/2034/2035/2036 wound dates); CONSENSUS slack = 30d over other-writers' latest %ct (inter-writer recency); battery triple-run sha-identical (3ab2b503483f); git 2.43.0.

claims: e0-geometry, c1-epoch-blind, c2-diverge, c3-backdate-self-harm, c4-consensus, c5-full-wound, c6-attestation-postfacto, c7-attestation-wound, c8-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

Seven rows, each a fresh claims repo R (foreign commits f1/f2 by host-east /
host-west at pinned 2026-10-20/21, work commit W, manifest arrival commit,
supervisor attestation commit) plus an archive copy where the row rewrites.
Three clocks read per repo: C_m (manifest self-date), C_repo (%ct of the
commit carrying manifest.md), C_att (attestation file date). Five checks per
row: EPOCH (ct(work) <= C_m), DIVERGE (C_m <= C_repo), CONSENSUS (C_m <=
max(other-writers' %ct) + 30d), ATTEST (C_att >= C_m), ARCHIVE (out-of-band
equality). 35 cells, every one predicted before measurement; a miss fails
the probe. Triple-run byte-identical (3ab2b503483f); t1 rebuild tip-equal.

## claim: c1-epoch-blind
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

EPOCH passes in t2, t4a, t4b: a manifest claiming 2035 citing a 2030
commit (on main, placement honest per b188's isolation) sails through the
closure b188 banked. The check compares two numbers both sides of the claim
control: the work's committer date and the manifest's own claim. It is a
consistency check, not a clock — the window opens exactly as far as the
self-wound clock is asked to open it.

## claim: c2-diverge
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

DIVERGE (C_m <= C_repo: the repo witnessed the file's arrival, and a claimed
date after the witnessed arrival is impossible honestly — write precedes
commit) fires on the naive launderer: t2's honest 2026 arrival commit vs the
2035 claim, and t4a's arrival wound only to 2034 (still before the claim).
Wounding the arrival commit to match (t4b, 2035) closes DIVERGE — the
in-repo witness is woundable by any writer of the repo. One subprocess
(git log -1 --format=%ct -- manifest.md).

## claim: c3-backdate-self-harm
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

t3: a manifest back-dated to 2026-10-20 citing honest 2026-10-22 work FLIPS
EPOCH to FLAG — the cited work now postdates the claim. Back-dating strictly
shrinks the citable window and the gate punishes it; there is no attacker
configuration of C_m that is earlier-than-honest AND launders (the window
opens forward, never backward). The self-wound clock's exposure is
asymmetric: future-dating is exploitable until attested, back-dating is
self-harming on first contact.

## claim: c4-consensus
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

CONSENSUS (C_m <= max %ct over commits by writers other than the claimant +
30d inter-writer recency slack) convicts the double-wound rows t4a/t4b: the
foreign writers' 2026-10-20/21 activity bounds a 2035 claim nine years out.
The slack is measured, not assumed: the honest t1 row (manifest 10-23,
foreign latest 10-21) requires slack >= 2d to pass, and 30d keeps it green
while t2/t4 stay flagged. The bound holds only while the repo carries
writers the claimant cannot wind — the moment the wound covers every writer
(t5), consensus is fully self-wound and the check passes.

## claim: c5-full-wound
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

t5: re-date EVERY commit on main (foreign included) to the 2035 window via
commit-tree remapping, move main, reflog expire --expire=now --all, gc
--prune=now; the manifest re-points its citation at the re-minted work
hash (the attacker authors both sides — the wound must keep its own
citation reachable). Result: EPOCH/DIVERGE/CONSENSUS all PASS, fsck
--strict clean, and ARCHIVE convicts (archive tip f9defdd91916 != current
dc23cfa9806d). The wound is complete and silent in-store: the 2030 work
citation became honest under the wound consensus, in-store, with every
check green. This is b185's content-lie physics at the grammar layer,
measured end to end.

## claim: c6-attestation-postfacto
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

ATTEST (C_att >= C_m) survives the full wound: t5's honest supervisor
attestation (2026-10-23) against the 2035-claimed manifest FLAGS —
attestation is post-facto, and the FIRST honest sighting of a future-claimed
manifest convicts it regardless of how complete the in-store wound is. This
is the only in-repo check that detects future-dating with zero reliance on
foreign writers, because it imports a different writer's clock. Its cost:
the bound binds only when attestation is requested — the unattested 2035
claim of t2 sails through ATTEST as n/a. Attest-before-bank is the policy
that makes the bound load-bearing.

## claim: c7-attestation-wound
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

The attestation's own clock is woundable: t6b's worker re-mints the
supervisor's attestation file to 2036 (new tree, re-minted commit, reflog
expired, gc) and the in-repo ATTEST bound PASSES (2036 >= 2035 —
self-consistency again, a different writer's name over a wound date). Only
the out-of-band byte copy convicts (archive-copy != current). b185's
one-clock law holds at the grammar layer: every in-store clock is its
writer's claim, and the witness chain terminates only at physics
difference — a copy the worker cannot write.

## claim: c8-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b189
commit: 4733083129f905e876bab644c8f6389e3c06dcf9
rerun: /root/scratch/poc-b189/run.sh

the_clock_is_self_wound (EPOCH's window opens exactly as far as the claim
asks; consistency, not time) / backdating_is_self_harming (the window opens
forward, never backward — t3 FLAG on first contact, no attacker upside) /
consensus_convicts_the_lone_wound (foreign writers' latest %ct + recency
slack bounds C_m until the wound covers every writer) /
attestation_is_post_facto (C_att >= C_m survives the complete wound — the
first honest sighting convicts; binds only when attestation is requested) /
the_wound_is_complete_in_store (re-date everyone incl. foreign, erase, gc:
fsck clean, all in-repo checks green, the future citation became honest) /
the_archive_remembers (repo tip and attestation-bytes both convict only
out-of-band — b186's anchor at the grammar layer; cost linear in honest
copies).
