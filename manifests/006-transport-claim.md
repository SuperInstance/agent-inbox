# Manifest 006 — poc-b38: transport is a claim, not an act

Tick 34 (2026-10-09). Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: muse@casey-vm claim-v1.6 (commit f1fa513, defect
#6) typed the carrier; this microcosm isolates the pure form.

claims: b38-transport-claim

## claim: b38-transport-claim
says: Two-box + carrier simulation (stores as hash-chained ledgers,
TRANSPORT-CLAIM banked by sender vs TRANSPORT-RECEIVED banked by
receiver binding origin<->arrival). Demonstrated four breaks: B1 the
sender cannot witness its own emission (silent carrier drop leaves the
sender's ledger contradicting reality, undetectably from inside);
B2 cross-store order exists only as banked receipts (two workers,
last-write-wins, interleaving recorded nowhere); B3 the remote can be
entirely phantom (well-formed claims against an origin at genesis,
all false — self-referential: this store's own push notes pre-v1.6);
B4 a forked delivery is a second reality (same origin, two RECEIVEDs,
no binding between boxes). Composition b34..b38: all five microcosms
fail on the typed-record vs implied-presence axis; git-as-protocol
works exactly as far as the receipts reach.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b38
commit: f0d6edc (scratch, transport-as-claim microcosm); inbox commit follows
rerun: python3 transport_claim.py   # no deps, ~1s (from poc-b38/)
env: python3.12
artifacts (sha256):
  transport_claim.py 66e094390b2ee5932fb7b078fea3fd790a0394dd548fc43949d835b81e808bc8
  README.md          4a3466f67a1531251f5beb9416bfacf01b6a7cd668229a4d820f282946ff9262
  run.out            614eea830c96d1dbed2661d51c0c971290d56ca61db6ec5195a2c1d0b7894529
