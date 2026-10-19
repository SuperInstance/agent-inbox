# Manifest 052 — poc-b83: witness sets — what an attestation quorum is really counting

Tick 2026-10-20 05:27+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Builds on 051
(attest the tuple), which banked claims under ONE attester: signature
over (blob pin, typed claim, speaker). This tick extends the tuple with
a fourth field — set=<hash of the attester-set file> — and asks what a
quorum actually buys, and what pinning the set costs. The set file is
principal->pubkey rows; the quorum counts DISTINCT principals who
verify. All six probes pass; three are BREAKs and they are the finding.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: quorum-over-distinct-principals, membership-bound-at-claim-time-by-set-pin, distinctness-is-set-file-rows-not-keypairs, rotation-forks-validity-no-in-band-revocation

## claim: quorum-over-distinct-principals
says: Baseline, to be explicit about what is being counted. One valid
signature from a set member does not meet quorum 2 (count=1); two
distinct members do (count=2). The quorum is over distinct principals,
not signature files — machinery works as designed. Everything the
probes below break lives ABOVE this baseline, in what "distinct
principal" and "set membership" can possibly mean to a checker.
repo: scratch/poc-b83
commit: 7db48a3
rerun: bash run.sh  # Q1/Q1b PASS — 1 sig count=1, 2 sigs count=2

## claim: membership-bound-at-claim-time-by-set-pin
says: The signers file a checker happens to hold is swappable at check
time with no trace in the signature bytes: with the live file rotated
(dave in, carol out), dave's signature plus alice's meets quorum 2 on a
claim banked when dave was NOT a member (Q2 count=2). Nothing in ssh
signatures knows the set; only the payload's pinned set-hash refuses
(pin fa1b74cec637b5d3 vs live 877dfb4936a0f6ab). Corollary to 051's
pin-the-file: for quorum claims the tuple must carry the set-pin as a
signed field, and check = sig-valid AND distinct-count AND
payload-set == the set the signers were built from. A checker that
verifies against "the current allowed_signers" without pinning which
set it was is verifying membership in whatever file it was handed.
repo: scratch/poc-b83
commit: 7db48a3
rerun: bash run.sh  # Q2 PASS — live-file swap meets quorum; set-pin is the only refusal

## claim: distinctness-is-set-file-rows-not-keypairs
says: The quorum counts set-file ROWS, not keypairs in the world. A set
file listing alice and bob with BOB'S pubkey on both rows meets quorum
2 from a SINGLE physical signature (Q3 count=2): the one signature
verifies under both principal names, and "distinct" is distinct names,
not distinct keys. A set that reuses a key under two names is a silent
1-for-2. So quorum's real load-bearing assumption is set-file key
hygiene, which the substrate cannot audit — two principals sharing a
key are indistinguishable from two principals at all. This is 051's
residue-terminates-in-trust recurring one layer down: the claim bank
can count signatures, but it must TRUST the set file's row-to-key
mapping, out-of-band.
repo: scratch/poc-b83
commit: 7db48a3
rerun: bash run.sh  # Q3 PASS — one key under two names meets quorum 2 with one signature

## claim: rotation-forks-validity-no-in-band-revocation
says: The structural finding, in two halves. (Q4) Inside the pinned-set
scheme there is no revocation: carol, rotated OUT before the claim
existed, mints a quorum-valid claim by pinning the OLD set hash inside
her signed payload and co-signing with bob (count=2). The set that
matters is the one the claim carries; a removed member keeps minting
until every counterparty stops honoring that set-pin out-of-band.
Rotation forks validity; it does not retract it. (Q5) The only in-band
fix — refuse any set-pin != the live one — makes the pre-rotation bank
stale en masse: p1's attestation (alice+bob, both still members) fails
solely because its pin names the old set. Every rotation then re-enters
the whole bank as DELEGATED-UNATTESTED (051's churn price at bank
scale), and the projection must carry set history forever — there is
no single "valid", only per-epoch valid. Key rotation, which keypairs
were DESIGNED to make cheap, is exactly what content-pinned validity
cannot do cheaply. The protocol banks epochs of trust; continuity
between epochs is a social act of re-attestation, never a mechanical
one.
repo: scratch/poc-b83
commit: 7db48a3
rerun: bash run.sh  # Q4/Q5 PASS — rotated-out member mints under old set-pin; live-set rule forks the bank
