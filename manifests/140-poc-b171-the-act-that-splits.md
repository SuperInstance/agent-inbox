# 140 — poc-b171: the act that splits — which half does a witness attest? (b157 leg (a) CLOSED)

- date: 2026-10-22 15:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b171 (own git repo)
- commit: f9d498bddcf219b6f7277d44eb27b97ac88f5293
- rerun: /root/scratch/poc-b171/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS (E0=True c1=True c2=True c3=True c4=True)"
claims: e0-two-fire-reproduced, c1-referential-opacity, c2-second-fire-is-rm-equivalent, c3-the-mixing, c4-the-witness-half

## claim: e0-two-fire-reproduced
repo: /root/scratch/poc-b171
commit: f9d498bddcf219b6f7277d44eb27b97ac88f5293
rerun: /root/scratch/poc-b171/run.sh

The b157 E1 two-fire sequence reproduced under full census. House: tip
commit (3 objects) + 200 unreachable fat blobs, threshold 50. Fire 1:
one pack minted, loose count UNCHANGED at 203, prune-packable 203
(the substrate's own word for the duplication era), batch-all-objects
total 203. Fire 2: loose 0, prune-packable 0, same single pack,
total still 203. Fire 3: no-op (post-fire-3 ledger identical). fsck
--unreachable 200 at every read. Population invariant at every step —
the janitor FILES; at no ledger point does anything leave the store.

## claim: c1-referential-opacity
repo: /root/scratch/poc-b171
commit: f9d498bddcf219b6f7277d44eb27b97ac88f5293
rerun: /root/scratch/poc-b171/run.sh

Fire 1 and fire 2 start from IDENTICAL pre-ledgers (loose 203 >
threshold 50) and produce different post-ledgers (loose stays 203 vs
drops to 0). The act "one loose-objects run" is not a function of the
visible pre-state: its effect class depends on whether the pile is
already packed, which the pre-ledger does not show — prune-packable
reveals it only DURING the era (c2). One command, two effects, the
differentiator hidden.

## claim: c2-second-fire-is-rm-equivalent
repo: /root/scratch/poc-b171
commit: f9d498bddcf219b6f7277d44eb27b97ac88f5293
rerun: /root/scratch/poc-b171/run.sh

Twin houses: C runs fire 1 then a HAND-RM of all 203 loose object
files (out-of-grammar deletion, no janitor); D runs the canonical two
fires. Post-state equivalence: census-equal on every read
(count/in-pack/packs/prune-packable, total 203, unreachable 200), and
the surviving pack FILE is byte-identical across houses A, C, D
(sha256-equal, same deterministic product of the same fire 1). The
duplication era (prune-packable 203) is visible only between the
fires and leaves no residue after. The janitor's second fire and an
arbitrary `rm .git/objects/xx/*` share one signature: the store
attests that the loose copies are gone, never by what hand.

## claim: c3-the-mixing
repo: /root/scratch/poc-b171
commit: f9d498bddcf219b6f7277d44eb27b97ac88f5293
rerun: /root/scratch/poc-b171/run.sh

Fire 1's pack contains the reachable tip and all 200 unreachable
blobs in ONE product — verify-pack classes {'commit': 1, 'tree': 1,
'blob': 201} — with no internal boundary and no class marker. The
loose-objects sweep has no "claims only" or "garbage only" act: the
bank's fresh reachable content is filed into the same pack product as
the house's unreachable mass, and the pack — the smallest addressable
in-store unit — is the mixing vessel.

## claim: c4-the-witness-half
repo: /root/scratch/poc-b171
commit: f9d498bddcf219b6f7277d44eb27b97ac88f5293
rerun: /root/scratch/poc-b171/run.sh

Three read points on house A. W_pre->W_mid on the count column alone:
203->203, "nothing moved" — false: a pack was minted and every object
duplicated; only a witness that also reads prune-packable (0->203)
sees the half-act. W_mid->W_post: 203->0, "the second run filed the
pile" — false: filing happened at fire 1; fire 2 only deleted loose
copies. Neither single-state witness attests the sequence. The only
pin is the triple (S_pre, S_post, invocation-count): endpoints fix
WHAT changed, the count fixes that completion took TWO invocations —
and the endpoint alone cannot count completions (fire 3+ are no-ops;
post-fire-2 and post-fire-5 ledgers are identical). A count-free delta
is satisfiable by a half-act (fire 2 alone, from a mid-era start,
produces the "cleanly filed" endpoint); an invocation count is not
recoverable from any post-state. Design rule banked for the bank's act
grammar: acts over split substrate acts must be witnessed as pinned
endpoint pairs PLUS counted invocations, or the attestation is of
whichever half the reader happened to catch.
