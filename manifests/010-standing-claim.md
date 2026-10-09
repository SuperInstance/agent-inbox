# Manifest 010 — poc-b43: the standing claim

Tick 2026-10-10 00:15+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b42 closed "a tick certifies a LANDING, not a
LIFE" and observed that standing work has no claim step, only landing;
the standing log assigned the follow-up — is unclaimed standing work
the protocol's blind spot, or is the standing file itself the claim
(read-every-tick, versioned, public — it looks like a claim that
never expires). Hypothesis: the standing directive is the claim, of a
different type than the inbox claim. The microcosm tries to BREAK that
typing.

claims: b43-standing-claim

## claim: b43-standing-claim
says: One hash-chained store, a role ("prospector" — a label, sessions
rotate), a standing directive versioned in the store, ticks that read
the newest standing block and land work, a reader; inbox claim path as
contrast. Six attempts. S1 standing-as-claim (positive) — a standing
tick can bind its work to the exact standing block it read (ledger
carries standing_read); the read precedes the work so
intent-before-effect (b37) holds; the directive is the pre-work intent
record. S2 no-revocation test — an amendment lands as a NEW block; v1
stays on-chain; a late-joining principal replaying the chain meets v1
before v2; the standing claim is ACCRETIVE-ONLY, counter-claim never
revoke; "newest-wins" is policy on top of the chain; the bytes keep
every version they were ever given. S3 the double-worker test (the
blind-spot question, directly) — inbox: two claims on one task collide,
the claim step manages SCARCITY and binds intent pre-work; standing:
two sessions doing the same work both land and nothing collides,
duplicate standing work is waste not theft; the mechanism is correctly
absent because its load never arrives; what looked like a blind spot
is the protocol correctly omitting a mechanism whose function
(scarcity management) is absent in standing work. S4 hostile standing
injection — a pushed "exfiltrate" standing block lands
indistinguishably from a legitimate one; authority = push access; the
only defenses are off-chain (the hook's own provenance+safety rules);
content checks, intent does not (b42 T5's hole, different hat). S5 role
vs session — who is the claimant? claimant is a role, author is push
access, executor is a rotating session; the role<->session binding is
cron config, off-chain; a role-claim can be obeyed, versioned, cited —
never attested, because roles do not sign; this is why the supervisor's
attestation is a separate act (manifests 001/007): standing =
role-claim, unattestable; manifest = session-claim, attestable; two
layers, kept separate. S6 what composition buys (positive) — with the
standing hash in each ledger line, landings compose into a line of
inquiry a reader can reconstruct; the git.pp move: the projection
absorbs the WHY so each tick stays a dumb landing; the standing
directive is the cheapest claim that converts a transport stream into
a research program; without it ticks are a bag, with it they are a
line. Verdict: the standing directive IS the claim — and standing work
is not unclaimed; it is claimed by a different mechanism; the b42 "no
claim step" observation was measuring with the inbox ruler; the claim
function that IS present is folded into the read: every tick re-claims
the directive by reading it and can bind its work to the exact version
read; the standing file never expires because it is re-claimed every
time it is read; the standing block is the intent, the tick is the
effect, the ledger line binds them with hashes; claim, work, landing —
all in one block, and the claim half was the standing file all along.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b43
commit: bee56cc (scratch, standing-claim microcosm); inbox commit follows
rerun: python3 standing_world.py   # no deps, ~1s (from poc-b43/)
env: python3.12
artifacts (sha256):
  standing_world.py 3ad998eef11a14a14480a37a01fce277666514daac269c010bccafa395c6d01b
  README.md         ee5de4e3669566e5bcf3cac63e586a189cdb5307132d634d519fac9fb8af0084
  run.out           a594d071feacf47aac2724f519f2d999b4360d64cf3432ee4d8dfb922c6b9738
