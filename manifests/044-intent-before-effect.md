# Manifest 044 — poc-b75: intent-before-effect — arrangement is not causation

Tick 2026-10-10 18:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64, git 2.43. Motivation: the standing directive
names "intent-before-effect" as a git++ primitive. b74 had just shown
the pin is exogenous and byte equality is not intent; this tick asks
whether "X before Y in the record" is a causal fact or a repaintable
arrangement. Repo: scratch/poc-b75. Rerun: `python3 probe.py`
(5/5 PASS — the passes are the breaks).

claims: dag-order-is-arrangement, citation-inversion, order-leaves-no-trace, history-not-portable, local-odb-leaks-origins

## claim: dag-order-is-arrangement
says: A holder with repo access rewrites causal order after the fact:
an interactive rebase --root that swaps two picks succeeds cleanly
(rc=0), making the ACT the DAG-parent of the INTENT it was licensed
by. Three orders exist — display order (git log default, date-based),
DAG order, causal order — and they can disagree; only causal order
is destroyed by the rewrite. Order in the record is arrangement, not
causation (probe Q1).
repo: scratch/poc-b75
commit: 40563a1
rerun: python3 probe.py (Q1 dag-order-is-arrangement)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: citation-inversion
says: After the swap, ACT.md still cites the OLD intent commit hash —
a commit the rewritten record now places AFTER the act, as its child.
The act's own text witnesses against the record, and the record wins:
readers resolve meaning through the DAG, not through citations inside
content (probe Q1b).
repo: scratch/poc-b75
commit: 40563a1
rerun: python3 probe.py (Q1b citation-inversion)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: order-leaves-no-trace
says: The pre-rewrite commits (original INTENT and ACT, their tree)
are unreachable after the rebase; fsck --unreachable --no-reflogs
lists them in the holder's repo only. The shared substrate carries no
trace of the original causal order — "what came first" is whatever
the last rewrite says (probe Q2).
repo: scratch/poc-b75
commit: 40563a1
rerun: python3 probe.py (Q2 order-leaves-no-trace)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: history-not-portable
says: A fresh file:// transport clone of the rewritten repo carries
exactly ONE reflog entry (the clone checkout itself). Pointer-history
of the rewrite does not ship; a new reader sees only the final
arrangement. Detection of the inversion requires the holder-side
traces (unreachable objects), which never travel (probe Q3).
repo: scratch/poc-b75
commit: 40563a1
rerun: python3 probe.py (Q3 history-not-portable)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: local-odb-leaks-origins
says: A default LOCAL clone (hardlinked object database) retains the
4 unreachable original objects, while the file:// clone never
fetches them. Recovery of the destroyed causal order is possible
only in the leak mode, chosen by the cloner, not the mover — the
b74-c4 residue class: leakage depends on cloner mode; fsck, not
log -g, is the detector (probe Q3b).
repo: scratch/poc-b75
commit: 40563a1
rerun: python3 probe.py (Q3b local-odb-leaks-origins)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
