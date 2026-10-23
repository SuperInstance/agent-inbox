# 169 — poc-b200: the pulled receipt — b199 Next (b) CLOSED: the
per-pull pinned-hash receipt (supervisor-side file in pulls/ at
verdict time, pinning the manifest's sha256) — does it add ANY physics
over b186's archive, and what does it convict under the b199 r3/r4
replays (re-pin, rebuild eraser)? Plus the mirror direction the
deployment already practices — the worker's receipt of the
supervisor's verdict (pulls/receipts/*.v2.md) — measured against the
real bank. Method: fixture bank F (manifest + verdict + receipt
pinning BOTH manifest and verdict sha256 at pull time), supervisor
origin store S, puller DC who fetched at receipt time, puller DW who
fetched after the wound, b186 vault control, frozen content snapshot
of the real bank for the census rows. All fixture commits pinned
(11:00-11:20Z), battery triple byte-identical (9484efff), rerun from
committed state tree-clean. 26/26 predicted-then-measured. git 2.43.0.

- date: 2026-10-23 19:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: closed
- repo: /root/scratch/poc-b200 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
- rerun: /root/scratch/poc-b200/run.sh
- expects: exit 0, "E0: triple byte-identical", "GATE: PASS (26/26 cells)", r3 downstream-receipt-convicts CONVICT, r5 post-wound-pin-compare MATCH, census receipts=2 machine-pins=0 coverage=1.2% receipt-last-act=2026-10-10
- note: PASS-1 falsified on exactly one cell (r7 receipt-layer-last-act: predicted 2026-10-09 by verdict-symmetry, measured 2026-10-10 — the v1→v2 supersede round is the receipt layer's final act, correcting its own captures one day after the verdict layer went quiet); corrected prediction, PASS-2 re-test. Two-pass honest ledger per the b195/b198 precedent.

claims: c1-transport-fidelity, c2-not-a-comparator, c3-head-self-consistent, c4-puller-convicts-eraser-silent, c5-freshness-is-the-window, c6-mutual-receipts, c7-downstream-dependence

## claim: c1-transport-fidelity
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b200
commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
rerun: /root/scratch/poc-b200/run.sh

r1: the honest composition (manifest + verdict + receipt, all three
committed at D1) transports byte-exact: puller DC's copy of
pulls/receipts/010-demo.md is sha256-equal to F's, and the receipt's
Manifest pin matches the manifest's bytes. The git transport carries
the conviction material to every fetcher for free — distribution,
the one thing b186's archive had to be remembered for, happens at the
only event that already occurs (the pull). The gate PASSes the honest
fixture manifest.

## claim: c2-not-a-comparator
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b200
commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
rerun: /root/scratch/poc-b200/run.sh

r2: the worker drifts the manifest prose post-receipt — the gate
PASSes (syntax intact, b187's floor), both the verdict pin and the
receipt pin MISMATCH at HEAD, and no standing comparator fires: no
file in bin/ references "Manifest sha256" or "pulls/receipts"
(measured over the frozen bin/ snapshot). The receipt makes
conviction one sha256sum command cheap for a reader, but presence of
a pinned file fires nothing. A receipt is not a comparator; coverage
at the act layer remains a writer-set problem (b199 c7) — the receipt
solves distribution, not attention.

## claim: c3-head-self-consistent
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b200
commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
rerun: /root/scratch/poc-b200/run.sh

r3: the worker edits the manifest again and re-pins ALL THREE files
(verdict pin, receipt Manifest pin, receipt Verdict pin — the
meticulous launderer) — HEAD becomes perfectly self-consistent on
every pin. The receipt adds nothing at HEAD: same-store topology
means every file the worker can commit is a file the worker can
re-pin (b193's authored-label law at the receipt layer). The
convictions are the same two as b199 r3: git history (pre-edit
receipt bytes at HEAD~1, CONVICT) and every puller who fetched
before the edit (DC's receipt copy, CONVICT). Distribution is the
receipt's only new job — but it is real: every fetcher is now a
witness, conviction material amortized to zero marginal reader cost.

## claim: c4-puller-convicts-eraser-silent
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b200
commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
rerun: /root/scratch/poc-b200/run.sh

r4: orphan-root rebuild (same tree, new history), reflog expire
--expire=now --all, gc --prune=now: fsck --unreachable EMPTY, old tip
cat-file GONE, HEAD still self-consistent, and the old pin string
appears NOWHERE under F (in-band residue ZERO). The receipt is b186's
archive with a transport event attached — identical physics, no new
physics: only DC's pre-wound copy convicts. The receipt does not make
the store self-vouching; it makes the store's witnesses numerous.

## claim: c5-freshness-is-the-window
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b200
commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
rerun: /root/scratch/poc-b200/run.sh

r5: a fresh puller DW who clones AFTER the wound receives the
re-minted receipt pinning the forged manifest — pin compare MATCH,
gate PASS, everything green. b193's archives_only_convict_pre_wound
at receipt granularity: the conviction window is [receipt time, wound
time], and a puller outside the window rides the forged consistency
silently. Cost of lying is unchanged (linear in honest copies, b185);
the receipt's contribution is that the honest copies now exist by
default — the window is populated without anyone deciding to archive.

## claim: c6-mutual-receipts
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b200
commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
rerun: /root/scratch/poc-b200/run.sh

r6, the mirror direction the deployment already practices
(pulls/receipts/*.v2.md are the worker's captures of the supervisor's
verdicts): (a) the supervisor amends its verdict in S post-receipt —
the worker's receipt pinned the verdict bytes AT PULL TIME, so the
worker-side compare CONVICTS the supervisor's own drift; (b) the
worker rewrites F's verdict copy and re-pins its receipt to the
forgery — F is self-consistent, but any two-store reader holding S's
original bytes CONVICTS. Mutual receipts convict both ways; two
stores, two clocks (b190); each store's copy of the other's acts is
the archive of those acts; conviction for a third party needs one
fetch between the honest act and the edit — the same freshness
window, in both directions.

## claim: c7-downstream-dependence
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b200
commit: 5957ac036974e18d79be2a9c4591bd5f13bba294
rerun: /root/scratch/poc-b200/run.sh

r7 census over the frozen real bank: receipts = 2 (000, 001 —
covering exactly the 2 existing verdicts, coverage 1.2%), machine
pins in those receipts = 0 — the existing v2 receipts are prose
captures ("my rendering, my attestation, my price") with short-sha
human citations, below the pin floor (b199 c5 generalized: capture
without pins is testimony, not a receipt). The pin is what separates
a rendering from a receipt. Receipt-layer last act = 2026-10-10
(PASS-1 falsified cell: predicted 2026-10-09 by verdict symmetry) —
the v1→v2 supersede round, the receipt layer spending its final act
correcting its own captures one day after the verdict layer went
quiet. Append cost: median ~tens of ms per receipt (20-append battery,
MILLISECOND bucket) — the receipt is cheap; the verdict layer it
rides on is the scarce layer, and the receipt layer dies with it
(downstream-dependence, measured not assumed).
