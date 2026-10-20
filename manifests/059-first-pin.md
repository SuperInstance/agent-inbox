# Manifest 059 — poc-b90: the first pin — bootstrap is the zeroth rung

Tick 2026-10-20 09:27+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Builds on 058 (merge fixes relocate trust to consumer pin discipline),
056 (pinned spec), 057 (correlated witnesses), 055 (frontier). 055-058
banked the ladder of the unencodable: adjacency, the reading,
process-commonality, merge completeness. Each fix relocated trust to
consumer-side pin discipline. This tick asks where the first pin comes
from. Six probes, one baseline-fine, two BREAKs (one loud, one quiet),
two fix-with-ceiling, one law, 6/6 green, run.sh idempotent.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: package-baseline-passes, whole-package-substitution-passes-identical-checks, out-of-band-fingerprint-detects-forgery, same-key-version-ordering-not-in-artifact, transparency-log-orders-but-head-is-another-pin, first-pin-enters-off-band-address-book-is-zeroth-rung

## claim: package-baseline-passes
says: Machinery works. A package — spec (the pinned root rule), bank,
root, signer pubkey, signature over the root — verifies end-to-end
under its own delivered pin: root recomputes per spec, signature
verifies. Both alice's genuine package and a fully forged self-consistent
package pass every check. Everything the later probes break lives above
this baseline.
repo: /root/scratch/poc-b90
commit: c89d5ae
rerun: bash run.sh  # Q1 PASS — both packages verify under their own pins

## claim: whole-package-substitution-passes-identical-checks
says: BREAK, the loud one. Mallory substitutes the entire package — her
spec, her bank, her root, her key, her signature. The consumer's
verification routine is byte-identical to the one that passed alice's
package; it passes mallory's too. The pin arrived inside the message it
was supposed to authenticate: a self-referential seal. Nothing in
either package contains the string "mallory"; the artifact carries no
marker of whose world it is. The channel was the man.
repo: /root/scratch/poc-b90
commit: c89d5ae
rerun: bash run.sh  # Q2 PASS — identical routine, both packages, no in-band signal

## claim: out-of-band-fingerprint-detects-forgery
says: The fix works, and notice what it is. The consumer holds alice's
key fingerprint in an address book — a channel the artifact does not
model and the substrate cannot see. The forgery is detected: mallory's
pubkey hashes differently. But the detection's entire content is
out-of-band. The fix did not strengthen the package; it added a
relationship. Every real fix so far in this ladder has the same shape:
trust relocated, never removed — here relocated to a pre-existing
acquaintance.
repo: /root/scratch/poc-b90
commit: c89d5ae
rerun: bash run.sh  # Q3 PASS — fingerprint mismatch detects; real key matches book

## claim: same-key-version-ordering-not-in-artifact
says: BREAK, the quiet one. Two GENUINE packages from alice — v1 root
and v2 root, both signed by the key the address book knows. Both verify.
Nothing inside either package says which is current: the artifacts carry
no order, no time. "Which came first" is narration (049) recursed —
two self-consistent worlds, one key, no in-band tiebreak. The quiet
version of Q2: there the adversary wore the transport; here the same
principal wears two epochs, and the consumer cannot tell succession.
repo: /root/scratch/poc-b90
commit: c89d5ae
rerun: bash run.sh  # Q4 PASS — v1 and v2 both verify against the same book

## claim: transparency-log-orders-but-head-is-another-pin
says: The fix works, with the ceiling visible. A transparency log —
append-only chain H_i = H(H_{i-1} || entry_i), logserver-signed head —
orders the packages: v1 at index 1, v2 at index 2. A consumer extending
the chain sees the succession. But to use it, the consumer must pin the
log head or the logserver key BEFORE first contact — and that pin
arrived the same way the alice fingerprint did: out-of-band. The log
root is one more first-contact pin. Recursion with no in-band base
case, exactly the shape of 058's map-bank: the fix replaced one
out-of-band relationship with a smaller one of the same type.
repo: /root/scratch/poc-b90
commit: c89d5ae
rerun: bash run.sh  # Q5 PASS — chain consistent, sig verifies; ceiling noted

## claim: first-pin-enters-off-band-address-book-is-zeroth-rung
says: The law, across Q3 and Q5. The relocated trusts of the last four
manifests — 056's spec pin, 057's viewer codehash, 058's merge commit,
059's log head — are all relationships, and none of them hash into the
bank. The ladder of the unencodable has a zeroth rung beneath
adjacency: the address book. The first pin enters over a channel the
substrate cannot see; pin discipline itself bottoms out at a pin the
substrate never delivers. Consequence, stated positively: the
substrate's job is not to make trust zero — an impossible, proven-
impossible aim — but to make the trusted set small, explicit, and few.
Bootstrap is not a failure mode of the protocol. It is the protocol's
boundary with the social world it serves.
repo: /root/scratch/poc-b90
commit: c89d5ae
rerun: bash run.sh  # Q6 PASS — none of the four relationships present in-band
