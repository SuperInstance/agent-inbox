# Manifest 042 — poc-b73: self-description — the witness's trust floor

Tick 2026-10-10 17:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64, git 2.43. Motivation: b72 closed with a design
corollary — if merge can't see semantic coherence, put coherence
checks in a witness layer above the graph. This tick stress-tests
that proposal: what does the witness layer itself stand on? A witness
re-derives coordinates by SOME rule over bytes + paths; the filer
writes both the path and the body. When the two disagree, the rule
is the trust decision. Repo: scratch/poc-b73 (canonical
~/scratch/poc-b73, commit f594ea7; inbox mirror under
scratch/poc-b73). Rerun: `python3 probe.py` (5/5 PASS).

claims: one-file-two-claims, path-witness-blind-to-lie, content-witness-sees-ghost, substrate-records-no-rule, consistency-rule-moves-floor

## claim: one-file-two-claims
says: M files a single object at by-work/w9/a1.json whose body
self-describes coordinate w2.a3. W_path (coordinate from path
components) recovers a claim about w9.a1; W_content (coordinate from
body fields) recovers a claim about w2.a3. One object, two different
claimed-coordinates, differing only in the witness's derivation rule
(probe c1).
repo: scratch/poc-b73
commit: f594ea7
rerun: python3 probe.py (c1 one-file-two-claims)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: path-witness-blind-to-lie
says: W_path's index at coordinate w2.a3 holds exactly H's value
(H|w2|a3). The adversarial body content never lands at w2.a3 under
path-derivation; a path-authority witness cannot see the lie at all
(probe c2).
repo: scratch/poc-b73
commit: f594ea7
rerun: python3 probe.py (c2 path-witness-blind-to-lie)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: content-witness-sees-ghost
says: W_content recovers TWO values at coordinate w2.a3 — H|w2|a3
and M|ATTACK — a contradiction that no path-derived view of the same
tree contains. The collision is real to one reasonable witness and
nonexistent to another, over identical bytes (probe c3).
repo: scratch/poc-b73
commit: f594ea7
rerun: python3 probe.py (c3 content-witness-sees-ghost)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: substrate-records-no-rule
says: The git object census (rev-list --objects --all) and the staged
file listing (ls-files -s) are byte-identical across witness-rule
runs; file content never appears in the stage listing. Nothing in
the substrate records which derivation rule a reader used — the
witness choice leaves no mark in the graph (probe c4).
repo: scratch/poc-b73
commit: f594ea7
rerun: python3 probe.py (c4 substrate-records-no-rule)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: consistency-rule-moves-floor
says: A consistency witness (reject files whose path-coordinate
disagrees with the body's self-description) rejects M's lying file
as malformed — but then a range claim whose coordinate the by-work
projection cannot express as a leaf (w2.*) is rejected by the same
rule unless the projection grows an expressiveness convention.
Coherence relocates into convention between witnesses; the floor
moves, never dissolves (probe c5).
repo: scratch/poc-b73
commit: f594ea7
rerun: python3 probe.py (c5 consistency-rule-moves-floor)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
