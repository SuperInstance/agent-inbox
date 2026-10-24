# 195 — poc-b226: the ordering invariant — b225 Next (c3) / b224 Next (c1) closed: the deployed erasure layer runs record_arrival BEFORE classify, and the repair leg's skip branch is phrased NEGATIVELY (skip iff ev != ATTENTION-FLAG). The b224 battery P2 note claimed the apparent equivalence to a POSITIVE phrasing (skip iff ev == MATCH) is an artifact of that ordering. Measured the 2x2 lattice — O1 record-first / O2 classify-first x N negative-skip / P positive-skip — over identical wound/repair event sequences, candidate tick-sweep-b226 = deployed v2.3 + --arrival-order + --repair-skip-mode (defaults = deployed, r0 byte-compat asserted). 42 cells, two honest-ledger rounds: PASS-1 falsified two predictions and root-caused both — P4a: the O2P harm is NOT fully self-healing-shaped, it trips rc=1 via flags_open = flags - len(healed) = 0 - 1 = -1 (a negative int is truthy in the exit expression) — the alarm is an accounting accident, not a designed signal, and a clamp-at-zero cleanup would delete the last alarm; P6a: the byte-ledger STATE is identical across the lattice but the O2P PRINT launders the same-pass CONVICT into MATCH (the leg's post-repair verdict overwrite) — the divergence is in the projection, not the state; P9a: the committed ledger-lag class is held by the SECOND wall (REPAIR-N/A-COMMITTED, head_sha == cur, b223 c8) — the architecture has two independent walls, the negative phrasing covers uncommitted first-sightings and the reference-moved guard covers committed lag — PASS-2 42/42 HIT, E0 triple byte-identical, rerun-from-committed tree-clean

- date: 2026-10-24 10:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b226 (subdir of scratch superrepo; fixture/ rebuilt by probe, gitignored)
- commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
- rerun: /root/scratch/poc-b226/run.sh
- expects: exit 0, "E0: triple byte-identical PASS", "BATTERY 42/42 HIT"
- note: candidate change this tick — tick-sweep-b226 = deployed v2.3 + two probe switches; defaults byte-identical to deployed (r0). Headline: first-sighting verdicts ride the ordering (s2: an honest committed edit reads erasure MATCH under record-first, FRESH under classify-first) but FLAG eligibility does NOT (s4: a pure revert heals identically at all four lattice points — ATTENTION-FLAG depends only on the persistent (file,sha) history) and the arrival ledger converges identically across orderings (s5: {A1:seq1, A2:seq2, B:seq3} at every point, including the point where the harm fired — the substrate is ordering-invariant at pass granularity, b091 no-chronology; verdicts are projections, the ledger is the correlation substrate). s3 HARM: under classify-first + positive skip, a first-sighting honest in-flight edit reads FRESH, the positive test (skip iff MATCH) does not match, the leg proceeds to git restore and DESTROYS the honest bytes (post-repair record is indistinguishable from a true heal: REPAIR row + FILE MATCH + repaired=1); the deployed negative phrasing is ordering-robust (O1N/O1P/O2N all SKIP-FRESH, bytes survive). s6: the byte-ledger state is untouched by the ordering; only the O2P print launders CONVICT to MATCH within the pass (projection-only laundering). s9: the committed ledger-lag state (honest edit committed, ledger not yet re-based, repair armed, no --accept) is held by the second wall — N/A-COMMITTED fires because in lag state head_sha == cur by definition; wall 1 (negative skip) and wall 2 (reference-moved guard) are independent, and lag + a further uncommitted tweak falls through wall 2 back into the s3 class. Deployment verdict: keep the deployed negative phrasing as a hard invariant — any future reorder of the erasure layer (or refactor of the skip branch to a positive test) silently re-scopes the repair leg from pure reverts to any convicting byte; the equivalence skip-iff-not-FLAG == skip-iff-MATCH is a theorem about the deployed ordering, not a property of the verdicts. the_last_alarm_is_accidental: the harm's only in-band alarm today is the negative flags_open accounting quirk; do not clamp it without replacing the wall it accidentally provides. LAWS: first_sighting_verdicts_ride_the_ordering / flag_eligibility_is_order_independent / the_skip_condition_must_be_stated_negatively / the_ledger_converges_regardless / the_laundering_is_in_the_projection / the_last_alarm_is_accidental / the_two_walls_are_independent.

claims: e0-geometry, s1-genesis-invariant, s2-first-sighting-rides, s3-skip-lattice, s4-flag-order-independent, s5-ledger-converges, s6-projection-laundering, s7-round-trip, s8-flag-isolation, s9-second-wall

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

Fixture store (git repo) + probe-managed state outside the store (b211
r5) + candidate tick-sweep-b226 (deployed v2.3 + --arrival-order
{record-first,classify-first} + --repair-skip-mode {negative,positive},
both defaults = deployed behavior) driven by subprocess at pinned
--tag values and pinned GIT_AUTHOR/COMMITTER_DATE. r0 asserts the
candidate at defaults is stdout-byte-identical to deployed v2.3 across
genesis + honest-accept lifecycle. 42 battery cells across 10 scenarios:
r0 compat, s1 genesis, s2 honest committed edit, s3-s6 the four-point
lattice over one lifecycle (genesis / honest accept / honest in-flight
first-sighting with repair armed / pure revert with repair armed), s7
commit-the-skipped-edit round trip, s8 two-file flag isolation under
classify-first, s9 committed ledger-lag under both phrasings.
Predictions written before measurement; two honest-ledger rounds
(three prediction defects caught and corrected — P4a, P6a, P9a);
final pass 42/42 on all three pinned-clock runs, diffs clean.

## claim: s1-genesis-invariant
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

Genesis reads NEW + FRESH in BOTH orderings, and the full genesis
stdout is identical across orderings. Deployed FRESH is keyed on
file-level first contact (the arrival record is absent), not on the
pass's write order — at genesis there is nothing yet to reorder. The
ordering invariant has a floor: it begins at the second contact.

## claim: s2-first-sighting-rides
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

An honest COMMITTED edit (first-sighting sha on an existing arrival
record) reads erasure MATCH under record-first and FRESH under
classify-first. first_sighting_verdicts_ride_the_ordering: the
classifier's verdict for a sha it has never seen depends on whether
this pass records before it reads. Under the deployed order the
record makes its own sha visible to the classifier (my == mx == fresh
max) — a first-sighting classifies as its own tip. Under classify-
first the classifier sees a stranger and answers FRESH. The verdict
stream is therefore a PROJECTION of the pass's write order onto the
same substrate — the first concrete split in the lattice.

## claim: s3-skip-lattice
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

The 2x2 lattice over the honest-in-flight first-sighting scenario with
the repair leg armed: O1N / O1P / O2N all read REPAIR-SKIP-FRESH and
the honest bytes survive untouched (the positive phrasing is correct
under record-first because first-sightings read MATCH there — the
equivalence is a theorem about the deployed order). O2P fires the
restore: REPAIR row naming cur->new where new == the last accepted
sha, the honest bytes DESTROYED, post-repair FILE MATCH, repaired=1.
the_skip_condition_must_be_stated_negatively: a skip branch must
enumerate its fire condition (what it does not fire on), never
presume the ambient verdict set — a positive test silently binds to
the ordering decision made elsewhere in the pass. PASS-1 correction
P4a: predicted the harm would be fully self-healing-shaped (rc=0);
measured rc=1 with flags_open=-1 — flags_open = flags - len(healed)
goes negative because the leg healed a file that never flagged, and a
negative int is truthy in the exit expression. The only in-band alarm
is an accounting accident; nothing in the output names the harm, and
an innocent-looking clamp-at-zero cleanup would silence it completely.
the_last_alarm_is_accidental.

## claim: s4-flag-order-independent
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

A pure revert (working bytes back to a previously-seen sha that is not
the max-seq tip) reads ATTENTION-FLAG and heals identically at ALL four
lattice points: same FLAG row, same REPAIR row, same healed bytes,
same green-after summary. flag_eligibility_is_order_independent: FLAG
depends only on the persistent (file,sha) history accumulated over
prior passes — reordering this pass's record-vs-classify cannot change
it, because the sha being classified was already in the record before
the pass began. The tripwire's conviction is a historical fact; only
the first-sighting classification is present-tense.

## claim: s5-ledger-converges
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

The arrival ledger contents after identical event sequences are
identical across all four lattice points — {A1:seq1, A2:seq2, B:seq3},
including the point where the harm fired (the false-positive restore
does not erase B from first-seen memory; repair heals bytes, not
history, b224 c10 verbatim). the_ledger_converges_regardless: the
(file,sha,seq) substrate is ordering-invariant at pass granularity —
seq assignment depends only on the pre-pass max, and record_arrival is
a no-op for re-seen shas under both orders. Verdicts ride the ordering;
the correlation substrate does not (b091 no-chronology-in-the-nexus at
pass granularity).

## claim: s6-projection-laundering
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

PASS-1 correction P6a. Predicted the byte-ledger verdict PRINT streams
identical across the lattice; measured divergence at O2P only: the
false-positive restore overwrites the verdict to MATCH before the FILE
line prints, so the T3 print reads MATCH where the other three points
read CONVICT. The byte-ledger STATE (ledger.txt) is identical
everywhere — only --accept re-bases the ledger and the leg never
writes it. the_laundering_is_in_the_projection: the harm does not
rewrite the ledger; it re-classifies the print. A downstream consumer
of the FILE rows (not the state) sees a MATCH and cannot tell a
healed wound from a destroyed honest edit — the b211 r5 same-fate
concern realized one layer up, at the verdict projection.

## claim: s7-round-trip
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

Committing the skipped honest edit + the --accept round trip converges
both orderings to a byte-identical steady state (rc=0, convict=0,
flags=0). The ordering difference is transient: it exists only in the
window between a sha's first sighting and its acceptance. The lattice
cannot be detected from steady state — only from in-flight verdicts.

## claim: s8-flag-isolation
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

Per-file flag isolation (b213 c2) holds verbatim under classify-first:
wounding one of two tracked files flags and heals exactly that file;
the untouched file reads MATCH and its bytes are untouched. The
ordering question is per-file independent — no cross-file coupling
appears under the reorder.

## claim: s9-second-wall
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b226
commit: 943ca8823e95bb2022d4f6911d569138c37dd88f
rerun: /root/scratch/poc-b226/run.sh

PASS-1 correction P9a. Predicted the committed ledger-lag state
(honest edit committed, ledger not yet re-based, repair armed, no
--accept) would be clobbered under O2P; measured REPAIR-N/A-COMMITTED
with the bytes surviving and the tick correctly reading convict=1
na=1. the_two_walls_are_independent: wall 1 (the negative skip
phrasing) covers UNCOMMITTED first-sightings (s3); wall 2 (the
reference-moved guard, head_sha == cur, b223 c8) covers committed lag
— in lag state cur == HEAD by definition, so the guard always fires.
The positive phrasing removes wall 1; wall 2 still holds the pure lag
class, but lag + a further uncommitted tweak (cur != HEAD, both
unseen) falls through wall 2 back into the s3 harm class. The deployed
architecture is two-deep by accident of design history, not by
redundancy planning — both walls are load-bearing.
