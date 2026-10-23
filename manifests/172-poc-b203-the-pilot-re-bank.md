# 172-poc-b203-the-pilot-re-bank.md

- task: poc-b203 — the pilot re-bank (queue item (a) open since b196; closes b200 next (a))
- repo: /root/scratch
- path: poc-b203
- commit: 70e6c34307584e345313ba501b067c252dc65668
- rerun: bash /root/scratch/poc-b203/run.sh (cd /root/scratch; ~10 min; replays 8 banked manifests at their cited commits in superrepo worktrees)
- expects: exit 0, "SUMMARY cells=22/22", "E0: triple byte-identical PASS"
- closure: sealed
- status: closed
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n

claims: c1, c2, c3, c4, c5

## claim: c1 — a citation is self-contained or it is not, now at live-bank scale: 3/8 banked witness-series manifests fail worktree-at-cite replay in three DISTINCT geometries, all invisible at their own ticks — b197 uncommitted-fixture (fixture/scripts unbanked, every script rc=127, GATE 19/24 vs banked 24/24), b198 uncommitted-fixture-snapshot (fixture/manifests bank snapshot absent at cite), b199 live-census leak (r6 reads the real bank; bank grew 167->171 manifests, attested-n 38->42, worker commits 365->368 between its tick and today — verdict time-indexed, drifts without any replay). Counter-class: b195/b196/b200/b201/b202 replay MATCH — self-contained closure is achievable: 5/8.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b203
commit: 70e6c34307584e345313ba501b067c252dc65668
rerun: /root/scratch/poc-b203/run.sh

22/22 cells HIT on PASS-4 (PASS-1/2 falsified and root-caused per the
two-pass honest ledger; PASS-3 one bookkeeping MISS, corrected), E0
triple byte-identical. b192 r4 predicted this class; the pilot measured
its frequency on the bank's own newest block: uncommitted-fixture,
uncommitted-snapshot, and live-dependency are three separate failure
geometries, and a manifest's own-tick PASS convicts none of them later.

## claim: c2 — the executable witness calibrates where static census misleads: the naive PIN/VOL marker band seals only 2/8 of the recent block (b201, b202) while misplacing b197 (no markers, determinism-by-construction) and four vol-hit manifests whose vol markers ride in fixture strings; the replay leg — not the marker census — convicts all three failure classes. b198's pass-3 calibration problem reproduced at pilot scale.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b203
commit: 70e6c34307584e345313ba501b067c252dc65668
rerun: /root/scratch/poc-b203/run.sh

Sealed-in-effect is a property of the re-run, not the text: the band is
advisory; the replay is the witness. A 5%-audit that stratifies by the
static band would sample b201/b202 (already clean) and miss the three
convictable classes; stratify by replay or by fixture-dependence texture
instead.

## claim: c3 — the composed admission floor is cheap and the attack surface stays closed: grammar-v3man retrofit (one header line, original bytes control-fail MALFORMED 8/8) + pinned receipts + MISSING->WINDOW->SIG->PIN admission + arrival ledger banked 8/8 honest manifests at 61 ms/manifest python-side (git legs only); all four attack lanes convicted at their predicted legs: A1 lazy launder -> UNBANKED-WINDOW, A2 consistent plain re-mint -> UNBANKED-SIG, A3 keyed back-date below the ledger wall -> ARRIVAL-DIVERGE (the keyed upper bound, b186), A4 tampered bytes + copied sig -> UNBANKED-SIG.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b203
commit: 70e6c34307584e345313ba501b067c252dc65668
rerun: /root/scratch/poc-b203/run.sh

Composition adds no new physics: b196 grammar + b200 receipts + b202
admission + b201 key-outside-store stack; the pilot shows they install
over real bank content without modifying it (bank and superrepo
read-only; the pilot bank is a pinned fixture store). Also measured: a
same-content date-move is an EMPTY change-set — git needs --allow-empty
to even mint the laundering commit, and the window leg then convicts it.

## claim: c4 — the seal lives on the audit side, measurably: replay-seal at admission extrapolated from measured walls is infeasible — the 8-manifest replay sweep costs 59 s per pass (b195 alone 35.1 s, its run.sh triple), 20.2 min naively scaled to the 164-manifest bank per admission pass, versus a 61 ms/manifest admission floor. Verifier-side sampling (audit-5% = the measured 59 s sweep) is the affordable seal; mandatory seal is not.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b203
commit: 70e6c34307584e345313ba501b067c252dc65668
rerun: /root/scratch/poc-b203/run.sh

Cost lines (COST- prefix) are excluded from the E0 diff (b192) but
captured in out/cost1.log. The P8 prediction is no longer an
extrapolation argument: it is a measured wall table per manifest.

## claim: c5 — a GONE manifest cannot carry closure: 003-b33-batchfix and 046-nexus-is-empty (b198 GONE census) resolve unreadable at their citations and were excluded from the re-bank; declaring sealed over unreadable bytes is false. Pilot census: 8 readable / 2 GONE of the 10 picked; all 8 readable retrofit clean, drift-clean (live subdir HEAD == cited commit 8/8, b191 swap check), and bank with receipts.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b203
commit: 70e6c34307584e345313ba501b067c252dc65668
rerun: /root/scratch/poc-b203/run.sh

Net policy shape for the re-bank of record: RESOLVE (header/claim-block
citation, verify resolvable) -> RETROFIT closure -> GATE (control on
original bytes) -> DRIFT -> RECEIPT (sha pin + HMAC sig, supervisor key
outside the store) -> ADMISSION (MISSING -> WINDOW store-native -> SIG ->
PIN -> arrival ledger) -> AUDIT-side replay sampling stratified by
fixture-dependence texture, never mandatory at admission.
