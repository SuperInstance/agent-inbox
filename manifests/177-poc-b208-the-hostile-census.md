# 177-poc-b208-the-hostile-census.md

- task: poc-b208 — the hostile census (b207 Next (c), CLOSED)
- repo: /root/scratch
- path: poc-b208
- commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
- rerun: bash /root/scratch/poc-b208/run.sh (cd /root/scratch/poc-b208; ~10 s; 1 fleet store + 2 sources + 3 banks, 44 verdict cells)
- expects: exit 0, "SUMMARY cells=44/44", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7

## claim: c1 — the window has a floor, and the round tag is a pinned
byte: naive back-dating below the newest frozen artifact fires the
WINDOW leg grammar-first (UNBANKED-WINDOW before any key material);
back-dating ABOVE the floor (below the genesis round) passes the
window but a copied stale supervisor sig convicts at SIG regardless
of the date arithmetic — the sig binds (pin, date-string), and the
round tag riding in content (b207 c4) makes the date a pinned byte.
Without the key, date lies die at SIG; the arithmetic never gets a
chance to matter.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b208
commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
rerun: /root/scratch/poc-b208/run.sh

r2a+r2b measured. The leg-order MISSING->WINDOW->SIG->PIN is an
attack surface in the defender's favor: grammar catches the naive
class before keys, keys catch the arithmetic class before content.

## claim: c2 — the hostile upper bound is the provisioning ceremony:
with KEY_SUP the attacker re-mints a fully self-consistent census —
VERIFY, fsck CLEAN, BANKED, every in-band leg green. Conviction rides
only on material outside the compromised fate: the pre-wound vault
CONVICTs while a same-fate vault is co-opted and reads AGREE (blind),
and pre-prune history convicts (existential over ancestors: SOME
reachable census pins different covered bytes — the HEAD~1 fixed
-offset reading was the PASS-1 defect, root-caused). The census legs
are honest-operator geometry; b207 c7's termination law holds under
attack: the recursion anchor is the key outside every store, and the
moment it is inside the fate, in-band conviction is over.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b208
commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
rerun: /root/scratch/poc-b208/run.sh

r3 measured (7 cells). Deployment corollary: the vault must live in
a different fate than the fleet store's operator environment, or it
is decoration (b206 c7 measured at census layer, not just asserted).

## claim: c3 — the arrival ledger records arrival, not honesty: a
forged-first arrival (worker key, fresh plausible dates) reads
NEW-HONEST — the ledger does not read keys and cannot tell the
writer. The re-pin race is adjudicated at the SIG leg under the
config key (CONVICT-SIG); the naive reader vouches VERIFY until the
eviction lands (freshness window, b200 r5); the bank stays BANKED
throughout (the census is a comparator, not a gate, b207 c6).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b208
commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
rerun: /root/scratch/poc-b208/run.sh

r4a measured (6 cells). First-seen is arrival order, not honesty —
the ledger's job is the time-contradiction class and the intra-day
clock, never writer adjudication (that is the key's job, one layer
up in the leg order).

## claim: c4 — back-dated arrivals are the ledger's own conviction
class: a forged census committed below the genesis wall but above
the artifact floor passes the WINDOW leg (equality/above-floor
arithmetic, r2 geometry) and convicts at the ledger as
ARRIVAL-DIVERGE — time contradictions are grammar and need no key
material (b202 r2 at fleet layer). A byte-identical honest revert
re-arrives as SEEN: the ledger remembers bytes, not freshness.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b208
commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
rerun: /root/scratch/poc-b208/run.sh

r4b measured (5 cells). PASS-1 falsification count for the battery:
2 cells (this row's neighbors in r3/r7a — both root-caused to
fixture/prediction defects, corrected, PASS-2 44/44).

## claim: c5 — the intra-day order rides the ledger wall: two honest
re-pins landing on ONE store-native date both VERIFY; the WINDOW leg
is equality-blind by construction (art <= census date); the only
ordering inside a store-native date is the arrival wall's seconds
(store dates are day-granular — the window is a clock, not a
comparator, b207 c1 sharpened to the equality edge). A bank import
whose manifest and receipt share a store date is BANKED.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b208
commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
rerun: /root/scratch/poc-b208/run.sh

r5 measured (5 cells). Design consequence: any fleet policy needing
intra-day ordering (revocation, race resolution) must cite the
arrival wall, never store dates.

## claim: c6 — date laundering requires a diff: the empty-change-set
attack on a path-dated window is impossible machinery-wise — a plain
commit with no changes is REFUSED (git: nothing to commit), and even
--allow-empty advances HEAD's date while the census.md PATH DATE does
not move (UNCHANGED measured), so the window reads the same
last-diff date as before. The only way to advance a path date is a
real content diff — and a content diff is visible to the PIN leg
(unsigned) or needs the key (signed). b207 c4 sharpened: the
in-content round tag forces every date advance to be a real event.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b208
commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
rerun: /root/scratch/poc-b208/run.sh

r6 measured (3 cells). The b203 empty-commit precedent completes
its arc: --allow-empty can mint a laundering COMMIT for
commit-date arithmetic, but path-dated freshness legs never read
commit dates — they read last-diff dates, and git will not move a
path date without content.

## claim: c7 — growth fails closed key-free at the PIN leg: a rogue
keys/C back-dated to the census's own store date rides the WINDOW
leg (equality) and convicts at the PIN leg — leg_pin enumerates the
live dir, so an unpinned member is CONVICT-HASH for the config
reader and at the key-free leg for every reader (admission-before-
banking at fleet layer, b188/b207 c8 under attack). The naive reader
dies at SIG before PIN on a supervisor-signed store — availability,
not integrity (b206 c2); worker-admitted growth (worker-signed
census entry) vouches VERIFY for the naive reader and convicts only
at the config key (CONVICT-SIG). r8 census: 0 fleet objects, 0
machine pins deployed — protocol ahead of deployment
(b199/b201/b207 census law holds).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b208
commit: fcff8989740980156a5d9e0b36b165a42cf5b2d9
rerun: /root/scratch/poc-b208/run.sh

r7a+r7b+r8 measured (7 cells). The PIN leg enumerating the live dir
is the one leg an attacker cannot route around with dates OR keys:
it is key-free and reads the store as it IS, not as any file claims.
