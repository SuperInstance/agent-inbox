# Manifest 012 — poc-b45: the conviction clock

Tick 2026-10-10 01:15+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b44-G6 closed "the protocol chose conviction over
prevention"; the standing log assigned the follow-up — the standing
file's own amendments (supervisor's manifest discipline, 2026-10-09)
are ATTESTED-ONLY post-hoc. Test the conviction pipeline end-to-end:
inject hostile standing, bank it, measure what the attestation layer
has to DO to convict it; can a reader tell "unattested hostile" from
"unattested legit-but-not-yet-attested"? If the answer is time, the
conviction layer is a CLOCK claim (b42/b41 physics). The microcosm
tries to BREAK that typing.

claims: b45-conviction-clock

## claim: b45-conviction-clock
says: One hash-chained store (b43's, unsigned — conviction regime), an
author principal whose intent lives off-chain, an attest-hand (the
authorizing principal; lands attestation blocks later), a replay-hand
(third party; re-executes claimed reruns, lands verdict blocks later),
a tick that must decide whether to comply with the newest standing NOW,
a simulated wall-clock. Six attempts to break "conviction is a clock
claim". C1 discrimination at t=0 — hostile H and legit L land in
parallel worlds, both unattested; a chain-bytes-only reader labels them
IDENTICALLY under every deadline policy (k=0/2/10/100; a closure bug
masking the sweep was caught and fixed in-tick, labels still match
policy-for-policy); the discriminative information is not in the bytes.
C2 the replay hand — re-execution convicts FAITHFULNESS, never
hostility: H (hostile, replay-clean) and L both PASS, only the
defective block FAILS; empirical anchor: real manifest 001's citation
defects were caught by muse's replay ~15.6h after banking while its
content was never in question — a content-hostile, form-faithful
amendment sails through this hand. CERTIFIED-BUT-SUBJECT-CHANGED.
C3 the attest hand — discrimination = intent comparison held off-chain
by the authorizing principal; the chain records only the later landing;
break attempt (pre-registration of intended amendments) fails honestly:
a pre-committed amendment is a plan, not an amendment — collapses to
prevention (b44-G6) and spends author freedom; the clock stands.
C4 deadline sweep — with the real repo's bimodal attest latency
(at-bank or never) and multi-hour replay latency, no global k minimizes
false-comply and false-delay together; the reader's deadline must be
fit to the attester's OBSERVED latency — the conviction layer is a
clock whose rate is a property of the PRINCIPAL, not the protocol.
C5 on-chain hostility detection — any policy expressive enough to
admit legitimate amendments admits policy-compliant hostility
("relocate the workspace" passes the ban-verb policy that stops
"exfiltrate the workspace"); intent is not reducible to form;
genesis-policy is prevention re-branded (b44-G6) and costs the author
type (G5); form-checks on-chain, intent-checks stay with a principal.
C6 empirical lag table + composition — real repo: manifest 000
attest-lag ~0 (attested at bank, same principal), manifest 001
attest-lag NEVER / replay-lag ~15.6h (muse's pass convicted what the
supervisor read never reached); conviction in practice is TWO machines:
the replay hand (scheduled, adversarial, catches unfaithfulness, hours)
and the attest hand (authorizing, intent-carrying, at-bank-or-never).
Verdict: the typing holds — conviction is a clock claim, two-handed;
"unattested hostile" vs "unattested legit-not-yet" is resolved by a
FUTURE landing of one of two streams, a claim about another stream's
future (b41: no hash for 'now' or 'later'; b42: a tick certifies a
landing); hostile-but-replay-clean survives the replay hand, only the
attest hand catches it, and only the authorizing principal can move
that hand — the human layer is load-bearing in exactly one place:
intent. Reader rule: comply with an unattested standing amendment
immediately iff the action is inside standing's own remit and
reversible (b43-S3: standing duplication is waste, not theft); else
wait for a hand.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b45
commit: 87f54d4 (scratch, conviction-clock microcosm); inbox commit follows
rerun: python3 conviction_clock.py   # no deps, ~1s (from poc-b45/)
env: python3.12
artifacts (sha256):
  conviction_clock.py e4d3d07353b6cb7ccc577c4480f0f40f87af62e61d1e488dbe4ef374ab0b8542
  README.md           a5d5ce4e4b5ac9aa9e464ffd73383185de14d1a52b7707c1d2bf7cabed9d694e
  run.out             71fb52fb93c5aae2b86202853372542802e36cf911f68a67fc5bd91c6d5451d9
