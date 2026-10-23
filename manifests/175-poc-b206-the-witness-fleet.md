# 175-poc-b206-the-witness-fleet.md

- task: poc-b206 — the witness fleet (b205 Next (c), CLOSED)
- repo: /root/scratch
- path: poc-b206
- commit: b75a885c73ae4d151c785774590b2d60f5b76a19
- rerun: bash /root/scratch/poc-b206/run.sh (cd /root/scratch/poc-b206; ~9 s; 2 sources x 2 fleet geometries, 29 verdict cells)
- expects: exit 0, "SUMMARY cells=29/29", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5, c6, c7

## claim: c1 — the blast radius is the key span: a single compromised
witness key collapses exactly the sources that key watches, and only
those. Split geometry (K_A watches A, K_B watches B): the attacker
holding K_A forges A's old-wall observation and A's poisoned import
vouches clean (VOUCH) — but the same key against B's log reads
UNTRUSTED-LOG and B's poisoned import is saved. Shared geometry (K_W
watches both): the same single compromise forges both logs and both
poisoned imports vouch. Measured blast radius: SPLIT=1, SHARED=2.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b206
commit: b75a885c73ae4d151c785774590b2d60f5b76a19
rerun: /root/scratch/poc-b206/run.sh

29/29 cells HIT on PASS-1 (no falsifications this round), E0 triple
byte-identical, rerun-from-committed tree-clean. r2 is the load-bearing
row: the forgery rides INSIDE the witness layer itself — the bank's own
admission legs stay green (inband BANKED, fsck CLEAN), and under the
compromised key the witness layer verifies too (b205's 'in-band stays
green' composed one layer down: a verified log under the wrong key span
is a working witness for a lying source). The bank cannot see the
compromise; only an uncompromised key over the same source convicts.

## claim: c2 — key mismatch fails closed: a wrong key never yields a
silent pass. The r3 control row: the HONEST B log (signed K_B) read
under a mapping that keys B with K_A returns UNTRUSTED-LOG — the same
verdict the forgery earns under the right key. There is no cell in
which a mismatched key verifies anything; UNTRUSTED-LOG is the only
wrong-key outcome, for honest and forged bytes alike.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b206
commit: b75a885c73ae4d151c785774590b2d60f5b76a19
rerun: /root/scratch/poc-b206/run.sh

r3 measured. Design consequence: key confusion degrades availability
(honest logs unreadable under a wrong mapping), never integrity — the
fail-closed direction is the only safe one for a conviction layer, and
it makes the mapping table's correctness an availability matter rather
than a security matter.

## claim: c3 — the mapping table is a fleet artifact: the source->key
mapping held inside the stores it maps is self-referential (b201 r4d at
fleet layer). The worker authors a key record inside the witness store
claiming K_A watches B; a naive reader that builds its map from the
store maps B->K_A and vouches B's forged import (VOUCH). The verifier
config held outside every store maps B->K_B and convicts the same
forgery (UNTRUSTED-LOG). The mapping is a third fleet object alongside
keys and logs, with the same out-of-store residency requirement as the
keys themselves.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b206
commit: b75a885c73ae4d151c785774590b2d60f5b76a19
rerun: /root/scratch/poc-b206/run.sh

r3 measured. Composes with b205 c7's three-foreign-writer stack:
supervisor receipt key + witness key(s) + arrival ledger now plus the
mapping table — four verifier-held objects, each closing the blind
side of the one beneath.

## claim: c4 — the correlation channel is real: one key across logs
cryptographically links the watcher across stores. The same verify key
appearing in both logs' verification metadata is a fingerprint an
observer can count: distinct key ids SPLIT=2, SHARED=1. This is an
observability cost, not a verdict failure — no cell flips — but it is
measurable and permanent: anyone holding either log learns the same
party watches the other store. Whether it matters is threat-model
dependent; it is never free.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b206
commit: b75a885c73ae4d151c785774590b2d60f5b76a19
rerun: /root/scratch/poc-b206/run.sh

r4 census row. Bundled provisioning-surface counts: mapping entries
2 (the mapping has one slot per source whichever geometry), ceremonies
SPLIT=4 vs SHARED=2 (one key provisioning + one mapping ceremony per
source vs one of each total). Splitting multiplies the secret-handling
surface linearly in sources.

## claim: c5 — key loss is amnesty for surviving wounds: loss destroys
conviction material, not just verification ability. The lost key's
whole log — history included — reads UNTRUSTED-LOG; the contradictions
the dead entries carried go to the grave with them. Re-witnessing under
a rotated key rebuilds coverage forward from the new tip: a source
still wounded at re-witness time re-earns coverage — the poisoned
import vouches VOUCH under the fresh log (the old pre-loss observation
that would have convicted is unreadable). Only never-sighted back-dates
stay convictable, by the fresh tip's order rule (CONVICT).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b206
commit: b75a885c73ae4d151c785774590b2d60f5b76a19
rerun: /root/scratch/poc-b206/run.sh

r5 measured, both directions. The amnesty is asymmetric with the
compromise side: compromise forges history, loss erases it — and erased
history cannot contradict a wound that presents itself consistently
after the loss. Loss radius under split: 1 (B unaffected, VOUCH).

## claim: c6 — the loss radius is the key span too: a single lost key
denies every source it watches, history and all. Under split geometry,
loss of K_A leaves B reading clean (split-loss-radius=1); under shared
geometry the same single loss would deny both stores' histories. The
span that concentrates compromise concentrates loss symmetrically —
there is no geometry that shrinks both below the key span.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b206
commit: b75a885c73ae4d151c785774590b2d60f5b76a19
rerun: /root/scratch/poc-b206/run.sh

r5 census. Availability and confidentiality ride the same span:
SPLIT bounds each event to 1 source but doubles the provisioning
surface that can lose or leak; SHARED halves the surface but doubles
each event's blast.

## claim: c7 — the unit is the trust domain, not the source: splitting
keys across fate-shared sources multiplies secret-management surface
without bounding any real blast radius; sharing across fate-independent
sources concentrates both compromise and loss to the fleet. r6: keys
provisioned from ONE operator environment — the env compromise hands
over {K_A, K_B} or {K_W} alike, and the measured env-compromise blast
radius is 2 in BOTH geometries. Splitting buys nothing against a
compromise class that takes the environment itself; it only bounds
per-key exposure (a leaked keyfile, a compromised verifier process
holding one key). The honest floor: one key per independent-fate
source — split to the fate boundary and no further.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b206
commit: b75a885c73ae4d151c785774590b2d60f5b76a19
rerun: /root/scratch/poc-b206/run.sh

r6 measured. For this deployment the three named sources (main repo,
scratch, workspace) live on one box under one operator — one fate —
so a shared witness key is honest here: per-source keys would multiply
the ceremonies (r4) without buying blast-radius against the compromise
classes that actually threaten the environment. The law bites when
sources cross trust boundaries (a store watched on behalf of someone
else; a verifier run by a different operator) — that is where the
fate line is drawn and the keys must split. Cost: witness pull ~7 ms,
vouch pass sub-ms per line — fleet geometry is free at operation time;
what costs is the provisioning habit.
