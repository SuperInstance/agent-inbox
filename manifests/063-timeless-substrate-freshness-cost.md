# Manifest 063 — poc-b94: the substrate is timeless — freshness machinery relocates risk, never removes it

Tick 2026-10-20 11:57+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Builds on 062 (re-anchor economics), 061, 060, 059, 055. 093 Q6 closed
with: "coverage and freshness are different axes; apps needing freshness
must bring their own clock." This tick lets one. A transfer claim gets
holder-signed timestamps, then a notary co-signs with its own clock.
Six probes — baseline-fine, loud BREAK, fix-with-harsher-ceiling,
measure (trust-root count), law (time-free evidence set), boundary
(transport vs validation) — 6/6 green, run.sh idempotent.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: holder-timestamp-baseline, key-mints-any-time-break, notary-equivocation-ceiling, freshness-adds-trust-root, timestamp-is-claim-not-hash, substrate-transports-time-only

## claim: holder-timestamp-baseline
says: Machinery baseline for an app that brought its own clock. A
transfer claim (fp1 -> fpm) carries issued_at, signed by alice; the
verifier checks signature under FPA and age = NOW - issued_at < 300s
against its own wall clock NOW. Both pass. Nothing in the repo
constrains NOW; it is app-side state the verifier supplies.
repo: /root/scratch/poc-b94
commit: 6494ed5
rerun: bash run.sh  # Q1 PASS — sig verifies, age 20s < window

## claim: key-mints-any-time-break
says: BREAK, loud, two-front. (a) The timestamp is signed by the SAME
key that signs the claim: mallory holding alice's stolen key signs a
backdated rival transfer, and BOTH claims verify end-to-end under
FPA — the machinery sees one holder, two transfers, zero conflict.
(b) The verifier's NOW is also app state: fast-forward it 40 minutes
and the fresh honest claim reads as expired; rewind and it reads
future-dated. Same bytes, opposite verdicts — verdicts attach to the
observer's clock, never to the evidence.
repo: /root/scratch/poc-b94
commit: 6494ed5
rerun: bash run.sh  # Q2 PASS — both transfers verify under fp1; clock shift flips verdicts

## claim: notary-equivocation-ceiling
says: The fix and its ceiling. A notary co-signs (claim-hash, saw_at);
the verifier now trusts the notary's clock instead of the holder's
word. But the notary signs whatever time it wants: two valid notes on
the SAME claim hash carry saw_at 11:59:50 and 11:20:00, both verify
under FPN, and no machinery detects the disagreement. 093 Q3's
reconfirm vacuity, one level up: the check passes identically for an
honest and an equivocating notary because the notary is the source of
the time-claim it co-signs.
repo: /root/scratch/poc-b94
commit: 6494ed5
rerun: bash run.sh  # Q3 PASS — note-a and note-b both valid, times disagree

## claim: freshness-adds-trust-root
says: The measure. Freshness machinery does not add a check; it adds a
trust root. The verifier's accept routine reads one trusted pubkey
before (holder key, custody required over time) and two after (holder
key at signing instant + notary honesty). And 060/061's re-anchoring
amortization FAILS to apply: the observer can re-anchor its own book
entries, but the notary is external — the observer cannot re-anchor a
root it does not control. What freshness bought with the second root,
it spent precisely the knob 062 said was the observer's own.
repo: /root/scratch/poc-b94
commit: 6494ed5
rerun: bash run.sh  # Q4 PASS — roots 1 -> 2; external root unreachable by re-anchor

## claim: timestamp-is-claim-not-hash
says: The law. A timestamp is a claim, not a hash. The machinery can
verify "notary signed this string"; the string's MEANING (this is when)
lives one level up, in whichever root grounds the notary's clock.
formally: freshness_check(C,T) = verify_sig(notary, C||T) AND
trust_root(notary_clock); the second conjunct is not computable from
the evidence set. No hash closes that loop; it closes onto trust. The
evidence set stays time-free — same bytes, same evhash, signed or
unsigned (an unsigned copy of the timestamp bytes changes nothing).
repo: /root/scratch/poc-b94
commit: 6494ed5
rerun: bash run.sh  # Q5 PASS — evhash stable, unsigned orphan invisible

## claim: substrate-transports-time-only
says: Boundary. Transport vs validation. The substrate carries
time-stamped, signed, hashed claims perfectly: the notarized transfer
crosses the bank, the state pin holds (pkg2 root == live bank root).
But delete the notary's clock from the observer's environment and no
byte in the repo gets younger or older — the repo cannot tell.
Machinery-native freshness exists in exactly one form: quorum ordering
(first-seen wins among N witnesses), which prices in N witness roots —
converting the freshness problem into 060's succession one level down.
git-as-protocol transports time flawlessly and cannot measure it at
all; clocks are app-side trust roots, priced per root.
repo: /root/scratch/poc-b94
commit: 6494ed5
rerun: bash run.sh  # Q6 PASS — pin holds; clock deletion invisible
