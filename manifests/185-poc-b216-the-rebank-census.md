# 185 — poc-b216: the re-bank of record, phase 1 — queue item (a) PHASE 1 OF 2: the full-bank census / resolve / drift / staged retrofit over all 187 manifests. Question: what does the re-bank confront at bank scale — how much is sealable, what is drifted, what is broken — and where does the worker phase honestly stop? Pipeline: CENSUS -> GEOMETRY (three repo classes by .git presence, not field string) -> RESOLVE (rerun bytes at cited commit) -> DRIFT (live HEAD == cited) -> RETROFIT STAGE (closure: sealed before claims:, only readable+drift-clean+anchor) -> v3man shadow gate -> ceremony boundary.

- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- date: 2026-10-24T05:45+08
- claim: phase 1 of queue item (a) DELIVERED — the re-bank of record confronts: 187 manifests, 53 cited/134 prose; resolve 53/53 READABLE (citation-complete, 0 GONE); drift 52 clean / 1 drifted (poc-b164 post-filing commit 1880acd over cited 4aef4a1); seal target 50 (40 staged + 10 already closed poc-b203..b212); v3man shadow gate: 43/53 cited MALFORMED today; prose claims: 117/134 carry claims: lines; superrepo hygiene 12 tracked-dirty / 147 untracked (nested own-repo class, expected). Five-pass honest ledger: 8 probe defects (f1-f8) falsified and fixed across passes — headline: PASS-3 read '10/10 sealed are false closure' and PASS-4 convicted it as probe defect f7 (gitdir_base ordering: /root/scratch has .git, path-field class misrouted to base=''); the bank's closure era was never broken. Worker-side phase stops at the receipt boundary: receipts = sha256 pin + supervisor HMAC sig outside the store (b201/b204/b206); worker self-mint = self-attestation (b199/b204 c5). Ceremony extrapolated cost: ~50 receipt commits + ~3s git-leg admission (b203 rates); the expensive leg is the audit-side replay sample, not admission. OPEN POLICY DECISION for the ceremony (Casey): 134 prose-only manifests have no executable witness — sealed would be false closure (b203 P1); options grandfather / closure:open+project+expect-sha256(prose pin) / pin-fleet layer (b212 shape, different substrate).
- status: banked
- attested: n
- witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- repo: /root/scratch
- path: poc-b216
- commit: 8ab2e043d77b0e52811a6ee889a4d0b31d6f1116
- rerun: bash /root/scratch/poc-b216/run.sh (~1 min; E0 triple + staged retrofit under out/staged/)
- expects: "SUMMARY cells=19/20", "IDENTICAL", "drift.clean"

## Evidence
- run1 log: /root/scratch/poc-b216/out/run1.log (19/20 HIT; residual MISS = manifest 183 texture: no claims: anchor — staged 40 not 41)
- E0 triple: run1==run2==run3 byte-identical
- sealed-but-broken final: 0/10 (PASS-3's 10/10 was probe defect f7)

## Next
- (a) phase 2: the supervisor ceremony itself — key provisioning outside the store (human act, b212), receipt mint over the 50-manifest seal target, admission legs MISSING->WINDOW->SIG->PIN + arrival ledger, replay audit sample (b203 rates); prose-only policy decision rides with it (grandfather / open+pin / pin-fleet)
- (b) pin-fleet provisioning on the real standing dir (unchanged — supervisor ceremony)
- (c) reader-habit economics (unchanged)
