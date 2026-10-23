# 167 — poc-b198: the migration battery — b197 Next (a) CLOSED:
b196 made `closure:`+`project:` grammar mandatory under gate-v3man and
b197 added expect-rc conjoining; both presumed the bank could migrate.
This battery measures what the migration honestly costs the 166-bank:
which manifests survive v3man as-is, which need field retrofits, which
cannot be sealed without re-banking. Method: fixture copy of every
banked manifest (rebuilt per run by run.sh), first-claim
repo/commit/rerun resolved mirroring the gate's own resolve_repo
(scratch/ is HOME-relative — pass-2's join(SUPER) turned 51 readable
manifests into GONE, falsifying pass-2's delta-shape prediction),
rerun-path bytes (run.sh + the py it names) read AT THE CITED COMMIT
via the superrepo for subdir members (b191: run at the citation, not
the checkout), classified by physics markers: PIN (GIT_AUTHOR_DATE /
GIT_COMMITTER_DATE / SOURCE_DATE_EPOCH), VOL (date +%s / $RANDOM /
mktemp / uuidgen / /dev/urandom / time.time / perf_counter /
datetime.now). Classes: SEALED-DECLARED (no VOL on rerun path AND
manifest carries expects:), SEALED-UNDECLARED (no VOL, no expects:),
MIXED (VOL + PIN compensating), UNPINNED (VOL, no PIN), GONE-MISS
(cited tree unreadable). Four-pass honest ledger: pass-1 falsified on
retrieval unit (physics lives in probe.py, not run.sh), pass-2 on repo
resolution + expects: flavor (0/37 banked expects: mention sha256 —
the bank's pin discipline is CONTENT-PATTERN pins, already bounded
projections per b194 rD), pass-3 on band calibration; pass-4 gate
semantics per b195 precedent (gate = internal consistency +
completeness; prediction hit/miss stays printed as the honesty
record). 802 claims, 164 manifests, 149 readable, 15 GONE-MISS.

- date: 2026-10-23 17:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b198 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: f11e6b76cfbbfe8c2f87bf54dc14740564815508
- rerun: /root/scratch/poc-b198/run.sh
- expects: exit 0, "E0: triple byte-identical", "GATE: PASS", census manifests=164 claims=802 expects=36, retrieval readable=149 GONE-MISS=15, classes SEALED-DECLARED=18 SEALED-UNDECLARED=92 MIXED=27 UNPINNED=12, delta retrofit=137 re-bank-or-grandfather=27, drift 0 of 149
- note: four-pass build; pass-4 gate = consistency + completeness, prediction record printed per check. Battery triple-run byte-identical (1c040f3c2b53). git 2.43.0.

claims: e0-geometry, c1-census, c2-retrieval, c3-classes, c4-delta-shape, c5-drift-null

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b198
commit: f11e6b76cfbbfe8c2f87bf54dc14740564815508
rerun: /root/scratch/poc-b198/run.sh

Fixture = a copy of every banked manifest copied by run.sh into
fixture/manifests/ (gitignored, rebuilt per run). The scan parses
header fields + the first claim block of each manifest with claims,
resolves repo mirroring check-manifest's resolve_repo, reads the
rerun-path bytes at the cited commit via `git show <commit>:<path>`
through the superrepo for subdir members (a subdir has no .git of its
own; SUPER does; the rerun token is an absolute path made repo-
relative), scans run.sh plus every .py it names for PIN/VOL markers,
classifies, and compares cited bytes to worktree bytes for drift.
Output is deterministic: every scanned byte is either a fixture copy
of a committed manifest or a git-show of a pinned commit. E0 triple
byte-identical across the battery (1c040f3c2b53); gate = consistency +
completeness with the prediction record printed as the honesty
witness.

## claim: c1-census
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b198
commit: f11e6b76cfbbfe8c2f87bf54dc14740564815508
rerun: /root/scratch/poc-b198/run.sh

164 manifests carry at least one `## claim:` block (of 171 files in
manifests/; 3 are addenda/demo files, 1 — 130-poc-b161-dose-half-ledger
— carries expects: but zero claim blocks and sits outside the
battery), 802 claims total, 36 manifests carry an expects: header —
all 36 in the poc-b131+ series. Zero manifests carry closure: or
project: fields: v3man-as-is survivors = 0. Prediction HIT (corrected
36 vs the naive 37 after manifest 130's exclusion was measured).

## claim: c2-retrieval
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b198
commit: f11e6b76cfbbfe8c2f87bf54dc14740564815508
rerun: /root/scratch/poc-b198/run.sh

149 of 164 rerun paths are byte-readable AT THE CITED COMMIT; 15 are
GONE-MISS — every one of them 001/003-015/046, the earliest block, all
`cited-tree-unreadable`: their short-sha commits (e.g. b9c90ad cited
by 000-firstlight) resolve in the superrepo but the rerun file is not
present at that commit's path (the early work was folded into the
superrepo without its per-commit file history — the objects exist, the
TREE at the citation lacks the rerun path). Migration consequence:
those 15 cannot be re-read, re-run, or retrofitted from the store; a
v3man adoption either grandfathers them as DELEGATED-UNATTESTED or
re-runs the work fresh. Retrieval prediction HIT only after the F4
resolution fix — the pass-2 miss count of 51 was an artifact, which is
itself the finding: a migration audit that resolves paths wrong
manufactures a fake lost-history cohort.

## claim: c3-classes
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b198
commit: f11e6b76cfbbfe8c2f87bf54dc14740564815508
rerun: /root/scratch/poc-b198/run.sh

Class distribution over the 149 readable: SEALED-DECLARED 18,
SEALED-UNDECLARED 92, MIXED 27, UNPINNED 12. The bank's physics is
mostly sealed (110/149 rerun paths never read a clock or a random
source), but the pinning discipline is prose-only for the pre-b131
era: 92 sealed manifests carry no expects: pin at all — their
determinism is a claim about code the manifest never vouched in-band.
MIXED 27: VOL on the rerun path with PIN compensation (GIT_*_DATE
pins volatile fixture minting — the pin is load-bearing exactly where
the clock is read; b197's rc conjoin at repo scale). UNPINNED 12:
clock reads with no pins. The sharp finding inside c3: 18 of the 36
expects-carrying manifests sit in MIXED or UNPINNED — half the
"pinned" bank reads clocks somewhere on the rerun path; the
content-pattern expects: survive that only because they vouch a
bounded projection (the gate line) and not the full output (b194 rD:
the vouch is exactly the projection's width).

## claim: c4-delta-shape
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b198
commit: f11e6b76cfbbfe8c2f87bf54dc14740564815508
rerun: /root/scratch/poc-b198/run.sh

The migration delta: 0 as-is; retrofit = 137 (92 add expects:+closure:
+project:; 18 re-point their existing content-pattern expects: at a
declared project: and add closure:; 27 declare closure: sealed +
project: bounded to the volatile-free subset their pins already
cover); re-bank-or-grandfather = 27 (15 GONE-MISS + 12 UNPINNED — the
UNPINNED dozen need either date-pinning patches or re-runs, the GONE
fifteen need fresh work). The shape FLIPS between pass-2 and pass-3:
wrong path resolution made the bank look majority-lost (retrofit <
re-bank); corrected, the honest finding is the opposite — v3man is a
field-addition job for 92% of the readable bank. Both directions were
predicted before their respective passes; the flip is the
measurement.

## claim: c5-drift-null
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b198
commit: f11e6b76cfbbfe8c2f87bf54dc14740564815508
rerun: /root/scratch/poc-b198/run.sh

Cited-commit vs worktree drift on every rerun-path file of all 149
readable manifests: ZERO diffs. The b191 r2 swap (uncommitted
checkout overwrite after claiming) has not happened at bank scale —
the checkout is clean at citation time on every rerun path. The
pass-3 prior of >=1 drifted manifest was wrong; 0 is the measured
value, and it is the load-bearing control for the whole battery: had
drift been nonzero, every class verdict would have had to be
re-derived at the cited commit (b191's rule) — the audit reads cited
bytes precisely so that future drift cannot launder past classes.
