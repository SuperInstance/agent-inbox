# 196 — poc-b227: the flags_open floor — b226 Next (c4) closed: b226 measured that under the O2P ordering (classify-first + positive skip) the repair leg heals a file the tripwire never flagged and the guardless binary's only alarm is an accounting accident — flags_open = flags - len(healed) goes negative, a negative int is truthy in the exit expression (rc=1), nothing names the harm, and a clamp-at-zero cleanup would delete even that accidental wall. This tick built and battered the designed replacement: candidate tick-sweep-b227 = b226 candidate + one post-act guard right after the flags_open computation (refuse negative flags_open: REFUSED line to stdout AND read.log, no SUMMARY, exit 2). 19 cells, two honest-ledger rounds: PASS-1 falsified five probe-side predictions (P2a: deployed v2.3 cannot express O2P at all — the switches are candidate-only, so the accidental-alarm baseline must be the guardless b226 candidate; P5a: the r2 lattice T3 was a pure revert — legitimate heal, flags_open=0 — the right dormancy evidence fetched with the wrong delta expectation, and the O1P/O2N points were never exercised; P7a: unseen committed bytes read FRESH under the default ordering so the negative skip fires — the legitimate positive geometry is a pure revert COMMITTED (seen bytes → FLAG, skip doesn't fire, b223 c8 reference-moved guard → N/A-COMMITTED, flags=1 healed=0); P8a: an untracked second file is not healed (N/A-UNTRACKED) so the double-harm fixture must track both files from genesis; P10a: the blast radius must be diff(b227, b226) — the b226 inheritance is manifest-195 attested, not re-litigated) — PASS-2 19/19 HIT, E0 triple byte-identical, rerun-from-committed tree-clean

- date: 2026-10-24 11:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b227 (subdir of scratch superrepo; fixture/ rebuilt by probe, gitignored)
- commit: 77ae4c1 (short; superrepo poc-b227 subdir) — full sha in scratch repo log
- rerun: /root/scratch/poc-b227/run.sh
- expects: exit 0, "E0: triple byte-identical PASS", "BATTERY 19/19 HIT"
- note: candidate change this tick — tick-sweep-b227 = tick-sweep-b226 + the floor guard only; delta +15/-0 lines (r6 cell), no repair-leg / verdict / tripwire logic touched. Headline: the guard converts b226's accidental in-band alarm into a designed refusal — under the identical O2P harm the guardless candidate reads rc=1 with flags_open=-1 in the SUMMARY (accident, nothing names the harm) while the candidate reads rc=2 with "REFUSED: flags_open floor violated" on stdout AND in read.log, NO SUMMARY, and the verdict rows byte-identical between the two (the delta is the accounting tail only). The harm itself still happens — the guard detects, it does not prevent (b112 verbatim at the accounting layer). DORMANCY is the safety case: candidate == guardless candidate full-output at O1P, O2N, O2P-on-a-pure-revert, and O2P without --repair-restore; steady zero not refused (exact boundary); the legitimate positive geometry (pure revert committed, FLAG + N/A-COMMITTED, flags_open=1, rc=1) byte-identical to deployed v2.3. Pre-act precedence intact: --repair-restore without --erasure still refuses in arg validation (rc=2, zero lines, state absent — b221), disjoint signature from the post-act refusal (rows + REFUSED, no SUMMARY). DEPLOYMENT VERDICT: deploy-only-with-Casey stands — the guard is a tripwire on the ordering invariant, unreachable by honest operation under deployed defaults (r0 byte-compat proves it), firing only on the un-deployed harm geometry or a future regression of the same shape. the_floor_is_postact_loudness: the b221 refusal law is pre-act-only; a post-act guard's correctness criterion is that it refuses the ACCOUNTING, keeps the receipts (arrival records persist under refusal — b204 c2), and can never fire on an honest tick. LAWS: the_floor_is_postact_loudness / negative_flags_open_is_a_designed_refusal_not_an_accident / the_guard_names_the_count / dormancy_is_the_safety_case.

claims: e0-geometry, r1-harm-delta, r2-dormancy, r3-legitimate-accounting, r4-double-harm, r5-pre-act-precedence, r6-blast-radius

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b227
commit: 77ae4c1
rerun: /root/scratch/poc-b227/run.sh

Fixture store (git repo) + probe-managed state outside the store (b211
r5) + three binaries driven by subprocess at pinned --tag and pinned
GIT_AUTHOR/COMMITTER_DATE: deployed v2.3, guardless b226 candidate
(CAND226), floor-guard candidate (CAND = b226 + guard). 19 battery
cells across 7 rows: r0 byte-compat vs deployed on the honest armed
lifecycle; r1 the O2P harm on guardless vs guard (same fixture events);
r2 dormancy (O1P / O2N / O2P-pure-revert / O2P-no-repair); r3 legitimate
accounting (zero boundary, positive open-flag vs deployed);
r4 double tracked harm; r5 pre-act precedence; r6 blast radius.
Predictions written before measurement; two honest-ledger rounds
(five probe-side defects caught and corrected — P2a, P5a, P7a, P8a,
P10a); final pass 19/19 on all three pinned-clock runs, diffs clean,
rerun-from-committed tree-clean.

## claim: r1-harm-delta
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b227
commit: 77ae4c1
rerun: /root/scratch/poc-b227/run.sh

Under the identical O2P harm (honest in-flight first-sighting edit,
repair armed): guardless candidate rc=1, SUMMARY present with
flags_open=-1 (accidental alarm — nothing in the output names the
harm); guard candidate rc=2, "REFUSED: flags_open floor violated:
flags=0 healed=1 flags_open=-1" on stdout, NO SUMMARY, refusal logged
in read.log with the pass tag, arrival receipt for the destroyed
first-sighting bytes persists in state/arrival/. Verdict rows
(FILE/ERASURE/REPAIR) byte-identical between guardless and guard — the
guard changes the accounting tail only. The working-tree harm still
happens (bytes destroyed, post-repair projection reads MATCH — b226
P6a laundering prints on both).

## claim: r2-dormancy
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b227
commit: 77ae4c1
rerun: /root/scratch/poc-b227/run.sh

Wherever the ordering invariant holds, guard == guardless, full output:
O1P and O2N lattice lifecycles (r0 in b226 attests candidate-defaults
== deployed, so the deployed-ordering domain is covered transitively),
O2P on a PURE REVERT (legitimate heal: flag fired, flags_open=0 — the
guard must not false-positive on a heal the tripwire DID flag), and
O2P WITHOUT --repair-restore (healed empty, flags_open = flags >= 0).
Dormancy is the safety case: the guard cannot fire on an honest tick.

## claim: r3-legitimate-accounting
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b227
commit: 77ae4c1
rerun: /root/scratch/poc-b227/run.sh

Zero boundary: steady green (flags=0, healed=0) prints SUMMARY, rc=0,
no REFUSED — the floor refuses negatives ONLY; an off-by-one would
refuse every honest tick. Positive geometry: pure revert COMMITTED
without --accept reads ATTENTION-FLAG + REPAIR-N/A-COMMITTED (b223 c8
reference-moved guard: cur==HEAD, ledger basis older) — flags=1,
healed=0, flags_open=1, SUMMARY present, rc=1 via the open-flag path,
NO REFUSED, byte-identical to deployed v2.3. The designed positive
accounting survives untouched.

## claim: r4-double-harm
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b227
commit: 77ae4c1
rerun: /root/scratch/poc-b227/run.sh

Two TRACKED files each carrying an honest in-flight first-sighting
edit at O2P: both heal (REPAIR rows for both), flags=0, healed=2,
flags_open=-2, REFUSED with the count named, rc=2, no SUMMARY. The
guard names the count, not a boolean. (PASS-1 fixture bug: an untracked
second file reads N/A-UNTRACKED and is not healed — the repair leg
never heals untracked files.)

## claim: r5-pre-act-precedence
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b227
commit: 77ae4c1
rerun: /root/scratch/poc-b227/run.sh

--repair-restore without --erasure on the guard candidate still refuses
in arg validation: rc=2, REFUSED line, zero verdict lines, state dir
absent — the b221 law (a refusal precedes every filesystem act) is
untouched, and the two refusals have disjoint signatures: pre-act =
nothing written; post-act = verdict rows + REFUSED, no SUMMARY.

## claim: r6-blast-radius
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b227
commit: 77ae4c1
rerun: /root/scratch/poc-b227/run.sh

diff(tick-sweep-b227, tick-sweep-b226) = +15/-0 lines, the guard block
only: the `if flags_open < 0` test, the comment, the refused string,
print, log_lines, sys.exit(2). Zero touches of restore logic,
ATTENTION-FLAG classification, or verdict rows. The inherited
b226-vs-deployed diff (switches + classify-first branch + skip rephrase)
is manifest-195 attested and not re-litigated here.
