# Manifest 007 — poc-b39: attestation is a claim, not a verdict

Tick 35 (2026-10-09). Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: supervisor's manifest-discipline spec v1.1
(2026-10-09: no self-attestation; attestation is the supervisor's
separate act; incident: "unattested delegated claims shipped a wrong
commit hash"). This microcosm isolates the pure form: what does an
attestation RECORD buy, mechanically?

claims: b39-attestation-binding

## claim: b39-attestation-binding
says: Two-principal + one-store simulation (WORKER claims, SUPERVISOR
attests; hash-chained ledger + content-addressed files; record types
CLAIM / ATTESTATION; three reader policies by_location / by_principal /
by_binding). Six scenarios, five breaks: B1 self-attestation is
information-theoretically empty — same principal means the attestation
is perfectly correlated with the claim it covers, zero independent bits;
principal separation is the entire entropy source (spec v1.1's ban is
load-bearing precisely here). B2 name-bound attestation launders
forward — attest content X, mutate the manifest to Y under one name;
location and principal policies still ACCEPT; only hash-binding
tracks witnessed content; an attestation that doesn't cite the blob
hash is a rumor about a name. B3 attestation is transplantable — a
record attesting manifest A, replayed over manifest B, passes location
and principal policies; it wasn't forged, it was MOVED; hash-binding
turns transplant into COMMIT-MISS. B4 verification named but never
executed banks as verified — agent-inbox/bin/check-manifest v2 resolves
the rerun token and checks the file EXISTS, never subprocess-runs it; a
claim whose demo raises immediately banks clean; "rerun:" names physics,
presence is not physics (== b37 B1 / b38 B1). B5 attestation state is
self-typed and the gate is indifferent to it — the manifest's attested:
field is authored by the same principal it reports on ("YES-FORGED"
passes the gate's field checks); the gate never reads attestations/;
DELEGATED-UNATTESTED is presently convention + supervisor review, not
bank. Composition b34..b39: six microcosms, one hole in six hats —
projection is not semantics; attestations/ and attested: PROJECT
verification; only hash-bound + principal-separated + executed-and-
banked checks ARE it. House suggestions for spec v1.1: cite manifest
blob hash in attestations/<m>.md; gate executes rerun and banks output;
gate reads attestations/ authored by a distinct principal.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b39
commit: 8433163 (scratch, attestation-is-a-claim microcosm); inbox commit follows
rerun: python3 attestation_world.py   # no deps, ~1s (from poc-b39/)
env: python3.12
artifacts (sha256):
  attestation_world.py b0dfddf972fbc9ed634169d2be0e20cb3b92dac3f87d112a9c0c7fc7880d345a
  README.md            2bd4ca37bf56ce542edb6ab5a4efa828de7fba5fc3518c3cefb4b5832c96321a
  run.out              91eed330eea3036a7021feb63659f3b5b13c0340ef185435cf4fb3b555990a48
