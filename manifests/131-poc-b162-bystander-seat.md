# 131 — poc-b162: the bystander's seat (post-reset conveyor convergence)

- date: 2026-10-22 03:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b162 (own git repo)
- commit: 5179d92
- rerun: /root/scratch/poc-b162/triple-run.sh
- expects: exit 0, "TRIPLE-RUN: byte-identical", "GATE: all pass"
claims: c1-bystander-structural, c1-restart-midflight, c1-sawtooth-crash, c2-regime-by-mass, c3-mtimes-frozen, c4-drain-three-seats, c5-garbage-firstclass, e0-midx-drop, e2-fill-ladder

## claim: e0-midx-drop
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The reset act `git repack -ad --cruft` DROPS the multi-pack-index (midx_entries=0 right after reset). The next plate round rewrites it and the cruft pack IS a listed member (midx records `.idx` names; the probe normalizes). The bystander sits in the index the batch fill reads — its exclusion from consolidation lives in the repack path, not in membership.

## claim: c1-restart-midflight
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The first resumed round after reset consolidates immediately (c1 r01: dupes 415 = main 12 + pile 403 folded at once), unlike a fresh house which accretes one round first. The conveyor restarts mid-flight: expire runs against a NONEXISTENT prior midx and deletes nothing, so both the pile and the pre-reset lag generation are live mass at the first fill.

## claim: c1-bystander-structural
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The cruft pack is NEVER folded across 12 resumed rounds (c1), even after the dose generations outgrow it at r06+ (rank flips: Q heads 1209/1612 > cruft 1200). The bystander's seat is not size-ranking — it is structural.

## claim: c1-sawtooth-crash
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The post-reset conveyor runs a sawtooth with an expire-drain CRASH (c1): dupes 415, 818, 1221, then r04 crashes to 0 (packs 4→3) as expire drains the lag generation the consolidation orphaned; recovery 806, 1209, 1612, 1624, 2015, 2027, 2418, 2430 = (12/2)·400 at r12. The b161 lag law holds BETWEEN crash events, not as a per-round invariant. b161's clean sawtooth was the pre-reset regime.

## claim: c2-regime-by-mass
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The reset MASS sets the regime, not the bystander seat (c2 control, cruft 4800, dose can't outgrow): no crash in 12 resumed rounds; dupes grow +403 EVERY round (dose/round, not dose/2); packs flat at 4; bystander present throughout. Same seat, different local law.

## claim: e2-fill-ladder
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

Ladder (houses {cruft C, main 3, hand-made packs}, ONE incremental-repack, mtime order [cruft, main, made...]): L2 (C=1200, made 415+403) → consolidation copies main+415 = 418; L3 (C=1200, made 403) → 406; L1 (C=500, made 50+100+200) → copies everything EXCEPT the bystander = 353; L4 (C=400, made 403 — the ONLY config where the cruft is NOT the largest pack) → NO consolidation at all. Empirical law fitting all four: the consolidation fires iff the cruft pack holds the largest seat, and never copies the bystander. b161's stated predicate (batch = second-largest+1, greedy by mtime, skip ≥ batch) reproduces L1–L3 only with a cumulative stop at second-largest+1 INCLUSIVE of the cruft, and cannot produce L4's refusal. The exact fill predicate stays OPEN pending source (all mirrors blocked this tick: jsdelivr 58B, kernel.org anti-bot, github 404).

## claim: c3-mtimes-frozen
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The `.mtimes` bill is byte-identical across 12 dosed + 2 idle plate rounds after reset: the freshness clock is frozen at the reset moment; even the janitor stops writing it. Micro-finding: the bill is not build-reproducible at byte level unless the loose OBJECT files' mtimes under .git/objects are pinned (`hash-object -w` stamps wall clock; the cruft repack copies those into the bill). Triple-run determinism required pinning them in dose().

## claim: c4-drain-three-seats
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The drain law updates after any reset: the lag still drains in one idle round (dupes → 0, loose → 0), but packs drain to THREE seats (two chain heads + cruft bystander), not b161's two. "packs → 2" becomes "packs → 2 + cruft packs".

## claim: c5-garbage-firstclass
repo: /root/scratch/poc-b162
commit: 5179d92
rerun: /root/scratch/poc-b162/triple-run.sh

The garbage becomes first-class in the physical ledger: at the dosed end state midx view 6048 / physical 8478 / fsck garbage 6000 — the per-sweep bill walks the entire bystander every sweep, priced at exactly its object count; pre-reset the same garbage was loose copies invisible to `in_pack` and pruned by the two-fire.

## evidence

- triple-run: `/tmp/b162-run1.txt` (== run2 == run3, byte-identical), exit 0, "GATE: 5/5 checks, 3/3 empirics".
- probe.py sha256: eb1aa913cfdfb3e9e3e4dec3cf4023d4fa7417af4eb8e052e7402263963655de
- triple-run.sh sha256: ccea7c28741f73ae9d2bde15387ff92593913595db54bf2f4451e3f67650239e
- README.md sha256: 4e4bbe91d7f1a79a008df3fddc99cf2849a076ca0d8b205177801d90aa62db3a
- env: GNU bash 5.2.21(1)-release, git 2.43.0, python 3.12.3, x86_64 (iZt4n0rgdtgyy9g7h03eewZ)

## witness

- session: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- tick: 2026-10-22 03:45 +08, slow-mind inbox hook (cron 9876fc9f)

## next

- (a) source-confirm the fill predicate in `midx-write.c:fill_included_packs_batch` (needs network or deb-src; blocked 2026-10-22) — L4's refusal is the discriminating datum.
- (b) does the sawtooth crash period track cruft_size/dose (crash at r04 with C=1200, D=400; predict crash round for C=2400)?
- (c) weekly whole-pack consolidation (`incremental-repack --batch-size=0`) against the bystander: is it still skipped, and does one sweep finally fold it (manifest 130 leg b still open)?
