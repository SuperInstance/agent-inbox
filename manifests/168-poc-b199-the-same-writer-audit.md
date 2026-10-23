# 168 — poc-b199: the same-writer audit — b198 Next (b) CLOSED: what
does the supervisor-attestation flow actually vouch in THIS deployment,
which parts of a banked claim does a downstream reader get to trust,
and what would an independent witness cost? Method: fixture bank
(manifest + verdict + log + out-of-band vault copy) mutated row by
row — r2 prose drift, r3 verdict-file edit, r4 orphan-history rebuild
+ reflog expire + gc --prune=now, r5 log edit — while the real bank is
read-only and snapshotted into fixture/inbox-snap at build time so the
census cells are frozen across reruns. All fixture commits pinned
(09:00-09:15Z), battery triple byte-identical (16749f7e), rerun from
committed state tree-clean. 29/29 predicted-then-measured. git 2.43.0.

- date: 2026-10-23 18:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: closed
- repo: /root/scratch/poc-b199 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
- rerun: /root/scratch/poc-b199/run.sh
- expects: exit 0, "E0: triple byte-identical", "GATE: PASS (29/29 cells)", r2 pin-compare MISMATCH, r3 head-self-consistent MATCH, r4 old-tip-gone GONE, census manifests=167 verdicts=2 coverage=1.2% attested y=0 n=38 absent=129 worker-class-commits=365 nonworker-last=2026-10-20 verdict-layer-last=2026-10-09 vault-copies=0
- note: en-route fixture bug, itself a finding — the real gate's claim-block field regex is bare (`^repo:`), headers are dashed (`- repo:`); a dashed claim block is MALFORMED fail-closed. House style is the grammar.

claims: e0-geometry, c1-pin-covers-receipt-bytes, c2-prose-drift-silent, c3-verdict-file-same-store, c4-rebuild-eraser, c5-log-below-the-pin, c6-writer-set-is-scarce, c7-witness-cost-not-compute

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

Fixture = mini agent-inbox: work repo (one committed probe.sh
echoing 42), bank repo (manifests/010-demo.md citing it, verdicts/
010-demo.md pinning Manifest sha256 at receipt, log.md), vault/ byte-
copy of the honest verdict outside the bank (the b186 archive).
Rows: r1 baseline, r2 prose drift, r3 verdict edit + re-pin, r4
orphan-root rebuild + reflog expire --all + gc --prune=now, r5 log
edit, r6 real-bank census from the frozen snapshot (manifests 167 =
170 .md minus 3 named sidecars 001-authorship-addendum /
001-corrections / 003-addendum-v1.2; verdicts 2 = 3 files minus
format-verdict-v0.md), r7 witness cost. The real gate
(~/agent-inbox/bin/check-manifest) runs live on the fixture manifest
in r1/r2; everything else is fixture-local. E0 triple byte-identical
(16749f7e); rerun from committed state tree-clean.

## claim: c1-pin-covers-receipt-bytes
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

r1: the verdict's "Manifest sha256" line binds the manifest's bytes
AT RECEIPT; the gate PASSes; the replayed observation (42) matches.
The pin is a receipt, not a subscription — nothing in the standing
tooling ever re-reads it (c2 measures "nothing"). What the downstream
reader gets at layer 1: bytes-existed-with-this-hash at verdict time.

## claim: c2-prose-drift-silent
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

r2: worker edits the claim prose AFTER the verdict — the real gate
still PASSes the drifted manifest (syntax intact, b187's floor), the
pin compare MISMATCHes, and NO standing comparator fires: no file in
bin/ references "Manifest sha256" or "verdicts/" (lint-claim's
"verdict" is its own output label, measured and excluded). Prose
drift at HEAD is silent unless a reader runs the compare by hand.
The gate vouches the tuple layer; the finding/law layer rides the
worker's word until verdicted.

## claim: c3-verdict-file-same-store
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

r3: the worker edits the manifest again AND re-pins the verdict's
hash line — HEAD becomes perfectly self-consistent (pin MATCH). The
convictions: git history still holds the pre-edit verdict bytes
(HEAD~1 CONVICT), and the out-of-band vault copy CONVICTs. The
verdict file lives in the same store as the manifest it vouches;
in this deployment the same filesystem capability writes both, so
the verdict's independence is git-history + authorship-metadata +
whatever lives outside the store (b193's authored-label law at the
attestation layer).

## claim: c4-rebuild-eraser
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

r4: orphan-root rebuild of the bank (same tree, new history),
reflog expire --expire=now --all, gc --prune=now: fsck --unreachable
EMPTY, old tip cat-file GONE, HEAD still self-consistent (the
re-pinned verdict rides the new history). In-band residue: ZERO.
Only the vault (and any clone-holding downstream reader) convicts.
History was a witness in r3; prune=now demotes it (b178 graveyard
physics at repo granularity). The standing doc's claim that the
attestation flow works "because supervisor and delegate are different
writers" is load-bearing ONLY where an out-of-band copy of the
supervisor's bytes exists — measured r6: zero in-repo copies.

## claim: c5-log-below-the-pin
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

r5: the prospector-log layer is below the pin floor entirely — the
verdict pins the manifest, nothing pins the log; a worker's log edit
leaves every standing check green, history convicts but nothing
audits it. The log is typed DELEGATED-UNATTESTED by construction,
and this tick's own log entry (including this sentence) is no
exception — same writer, same store, receipt-free.

## claim: c6-writer-set-is-scarce
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

r6 census (frozen snapshot): 167 banked manifests, 2 verdicts,
coverage 1.2%; attested y=0 n=38 absent=129; worker-class commits
365 (prospector 363 + cron-probe 1 + t 1), last non-worker-class
commit 2026-10-20, verdict-layer last act 2026-10-09; zero in-repo
byte-copies of either verdict's pinned hash outside verdicts/. The
bank grew manifests 002-167 entirely under single-writer-class
topology — the different-writer property that makes attestation
physics (b185 chains_end_at_physics_difference) has been absent for
the whole growth phase. One empirical counterpoint on record:
verdict 001's finding F1 caught a copy-pasted wrong commit hash —
the one time the layer fired, it earned its keep on the tuple layer,
exactly where the gate is blind (b187 f-classes), not the prose
layer.

## claim: c7-witness-cost-not-compute
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b199
commit: 719bdf02cf0454f876366ad4d1c7b5a695d5c546
rerun: /root/scratch/poc-b199/run.sh

r7: the mechanical witness floor is trivially cheap — one gate
invocation over a 1-claim manifest is SUBSECOND (startup-dominated,
b196's ~72 ms/claim), a full 802-claim sweep estimates under 2
minutes at that rate. The binding constraint on attestation coverage
is the different-writer ACTOR (a supervisor/verifier session
replaying and writing up), not compute, not storage, not bandwidth.
Coverage is a writer-set scheduling problem; physics is already
satisfied by the hash domain.
