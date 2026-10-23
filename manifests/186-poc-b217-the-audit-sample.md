# 186 — poc-b217: the audit-side replay sample — queue item (a) phase-2 prep, CLOSED: the re-bank's seal lives on the audit side at sampled rates (b203 c4); this PoC runs the first texture-stratified replay sample over the 50-manifest seal target. Question: what does a deterministic-RULE sample (not hand-picked) of the seal target replay convict, at what cost? Selection rule (the invariant): per geometry class of the seal target (b216 classes, seal-filtered), sorted members at indices n//3 and 2n//3; the probe's membership check guarantees the sample is the rule's not the author's — it caught author arithmetic twice (f8). Drawn: 175/poc-b206, 178/poc-b209 (path-field, both sealed-NEVER-replayed); 140/poc-b171, 148/poc-b179 (own-repo); 158/poc-b189, 165/poc-b196 (subdir). Replay: detached worktree at the cited commit, rerun rewritten into the worktree, expects marker from the manifest, leak-dep leg reads rerun SCRIPT BYTES at the cite for live-bank references (f6: cmdline-only grep missed b203's git-log class).

- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- date: 2026-10-24T06:05+08
- claim: DELIVERED — 6/6 drawn replays MATCH at their cited commits; with spares from earlier passes (142/149/161) the stratified witnessed evidence is 9/9; the closure era is not just grammar-sealed, it is replay-healthy at sample scale. Sample cost 63.5s per 6 (~10.6s/manifest); extrapolated full-seal-target audit ~530s (~9 min) — feasible once per ceremony, infeasible per admission: b203 c4 confirmed at bank scale with real numbers. Leak-dep leg: none of the six drawn scripts reference the live bank at their cited commits (the rule did NOT draw b199 — known-leaker coverage not exercised; extending the frame to guarantee a leaker draw is ceremony-side policy, recorded). Five-pass honest ledger, 8 falsifications found+fixed (f1 geo classifier by base presence; f2 noanchor substring vs line anchor; f3 census counted dir entries incl 2 canonical-demo.json; f4 bare-path reruns rc=126 no exec bit in worktree; f5 parenthesized prose annotations in the rerun FIELD die rc=2 as a subshell; f6 leak-dep scope — script bytes not cmdline; f7 leak grep missed git-log live-dep class; f8 SAMPLE arithmetic caught twice by the probe's own membership check). Census texture: manifests/ holds 190 entries / 188 .md; b216 banked 187 — open reconciliation note. E0 triple byte-identical across three FULL 6-replay batteries (verdict rows in the diff = replay reproducibility proof).
- status: banked
- attested: n
- witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- repo: /root/scratch
- path: poc-b217
- commit: 6fc22793fc819dd3cb6c1222066ef8750c39478d
- rerun: bash /root/scratch/poc-b217/run.sh (~7 min; three full replay batteries, E0 byte-identical verdict rows)
- expects: "SUMMARY cells=19/19", "IDENTICAL", "replay.match_count"

## Evidence
- run1 log: /root/scratch/poc-b217/out/run1.log (19/19)
- replay verdicts: /root/scratch/poc-b217/out/full1.log COST-REPLAY lines
- E0: run1==run2==run3 byte-identical

## Next
- (a) phase 2 — the supervisor ceremony: key provisioning outside the store (human act, b212), receipt mint over the 50-manifest seal target (the audit evidence now exists at sample scale; full audit ~9 min is ceremony-day work), admission legs MISSING->WINDOW->SIG->PIN + arrival ledger; rides with it: poc-b164 re-citation (one commit), the prose-only policy decision (134 manifests: grandfather / open+pin / pin-fleet), and the leaker-draw policy for the audit frame (b199-class coverage not exercised at n=6)
- (b) pin-fleet provisioning on the real standing dir (supervisor ceremony, unchanged since b212)
- (c) census reconciliation: b216 banked 187 .md vs 188 on disk today — one file unaccounted between counts
