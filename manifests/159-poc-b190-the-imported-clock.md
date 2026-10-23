# 159 — poc-b190: the imported clock — b189 asked whose clock vouches a manifest's date; this asks whose clock vouches its CITATION when the cited commit lives in another repo: two stores per row (H home, foreign writer host-home / W claims store, workers SID+EAST, attestor SUP), the citation fetched into W and parked under refs/citations/<row>, six checks per row (EPOCH ct(cited)<=C_m, DIVERGE, CONSENSUS+30d, ATTEST, PLACE, ARCHIVE of H's byte-copy) x 7 rows = 42 cells — the cited object arrives hash-bound so the claims store's writers cannot re-date it without breaking the hash (breaking the citation): an H-side writer-set wound (2038) is EPOCH-readable inside honest W (t3), W's own complete wound cannot silence it (t3w EPOCH FLAG persists; the only local silence move re-dates the cited commit, changes its sha, and dangles the manifest's citation into EXISTENCE-MISS after the settled prune — louder, not quieter), while the claim date itself stays W-local and woundable (t2 convicted exactly as b189); an unplaced foreign object is still cat-file-readable so EPOCH is blind to placement — the citations-ref convention is the anchor's gate (t4 FLAG -> t6 PASS); and the double born-wound (both stores minted already-lying) is silent everywhere in-store with fsck clean and matching archive tips (t5) — b185's forge-both physics at repo granularity, cost linear in honest writer-sets: 42/42 cells measured-as-predicted, laws banked

- date: 2026-10-23 09:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b190 (subdir of scratch superrepo; fixture/ rebuilt by run.sh, gitignored)
- commit: 350ada11e147a298356a8ed7dc6793814c4f9069
- rerun: /root/scratch/poc-b190/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "PROBE OK", "PREDICTIONS: 42/42 cells measured-as-predicted", matrix rows t1 all-PASS, t2 DIVERGE+CONSENSUS+ATTEST FLAG, t3/t3w EPOCH+ARCHIVE FLAG, t4 PLACE FLAG, t5 all-PASS with fsck clean in both stores, T3W-CITE-WOUND old-bytes present False, T4-PHANTOM rev-list visible False
- note: fixture clock pinned (2026-10-01..23 honest window; 2030/2035/2036/2038 wound dates); CONSENSUS slack = 30d over other-W-writers' latest %ct (b189's recency slack, unchanged); battery triple-run sha-identical (fea309deb15b); git 2.43.0. Measured en route: `git remote add` configures the standard refspec, so a bare fetch also parks refs/remotes/home/main — every row drops it; the citation convention is refs/citations, not remote-tracking. Also measured: gc --prune=now's first pass can race just-written object mtimes (old citation bytes survived pass one, pruned by pass two — the b181 timing leg inverted); presence checks after a wound must settle the prune before reading.

claims: e0-geometry, c1-imported-clock, c2-local-claim-clock, c3-wound-is-local, c4-phantom-hole, c5-forge-every-set, c6-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b190
commit: 350ada11e147a298356a8ed7dc6793814c4f9069
rerun: /root/scratch/poc-b190/run.sh

Seven rows, each a fresh store pair: H (home, two commits by host-home
at pinned 2026-10-01/02, or born-wounded 2035 in t5, or writer-set-wound
to 2038 in t3/t3w/t4 after an archive copy) and W (the claims store:
baseline by host-east, work + manifest by SID, attestation by SUP). W
fetches the cited commit out of H and — except the phantom row — parks
it under refs/citations/<row>. Six checks per row: EPOCH (ct(cited) <=
C_m), DIVERGE (C_m <= arrival %ct), CONSENSUS (C_m <= max other-W-
writers' %ct + 30d), ATTEST (C_att >= C_m), PLACE (cited is-ancestor of
the citations ref), ARCHIVE (H's out-of-band byte-copy tip == H's
current tip). 42 cells, every one predicted before measurement; a miss
fails the probe. Triple-run byte-identical (fea309deb15b); t1 rebuild
tip-equal in both stores.

## claim: c1-imported-clock
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b190
commit: 350ada11e147a298356a8ed7dc6793814c4f9069
rerun: /root/scratch/poc-b190/run.sh

The cited object enters W's store hash-bound, and its %ct is the home
writer-set's claim, not W's. t3: H's writer self-wounds every H commit
to 2038 (archive copied first); W is honest through and through; the
manifest claims an honest 2026-10-23. EPOCH FLAGS — the foreign clock
is readable inside W even though no W writer had anything to do with
it, and ARCHIVE flags independently (H's wound is convicted by its own
pre-wound byte copy). The citation is a clock import: content-addressing
carries the foreign writer's time claim across the fetch boundary
intact, and the hash domain (b34) is what makes the import unfalsifiable
in transit.

## claim: c2-local-claim-clock
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b190
commit: 350ada11e147a298356a8ed7dc6793814c4f9069
rerun: /root/scratch/poc-b190/run.sh

The claim date stays local. t2: a manifest claiming 2030 citing honest
2026 home work — EPOCH passes (the citation predates the claim), and
the conviction rides W's own writer-set exactly as b189 measured:
DIVERGE flags (W witnessed the file's arrival at 2026), CONSENSUS flags
(host-east's 2026 activity + 30d recency slack against a nine-year-out
claim), ATTEST flags (the supervisor's honest 2026 sighting). Two
objects in one manifest, two writer-sets: the claim rides W's consensus,
the cited fact's existence-date rides H's. Whose consensus bounds, then?
Each side's statement rides the consensus of the store its bytes live
in — and the binding between them is nothing but the hash domain.

## claim: c3-wound-is-local
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b190
commit: 350ada11e147a298356a8ed7dc6793814c4f9069
rerun: /root/scratch/poc-b190/run.sh

t3w: W's complete wound — every main commit re-dated 2035 via
commit-tree remapping, reflogs expired, gc — and the manifest's own
date line left honestly at 2026. The H-bound citation sits under
refs/citations, off main: untouched, still 2038. EPOCH FLAGS. W's
wound cannot reach into H's object without breaking the hash, and
breaking the hash breaks the citation: the measured silence move
(re-date the cited commit itself) changes its sha
(04370673270d -> a523c934dc97), the manifest still names the old one,
and after the settled prune the old bytes are gone from the store —
EXISTENCE-MISS, louder than the FLAG it replaced. (Measured timing leg:
the wound's first gc --prune=now raced the just-written mtimes and the
old bytes survived; the second pass pruned them. Presence checks after
a wound must settle the prune.) The wound is local; the imported clock
is not woundable by the wounding party at any price the claim can pay.

## claim: c4-phantom-hole
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b190
commit: 350ada11e147a298356a8ed7dc6793814c4f9069
rerun: /root/scratch/poc-b190/run.sh

t4: the cited commit fetched into W but placed on no ref (with the
remote-tracking ref deleted and the store gc'd --prune=never): cat-file
-t reads commit, rev-list --all never sees it. EPOCH still reads its
%ct and passes. The anchor's immunity to local wounds is only as strong
as the gate's placement check — b187's phantom class, now load-bearing
for cross-repo citations: a dangling foreign object is a wound-hole an
attacker can mint at will (write any dated object into the store, cite
it, drop the ref). t6: parking the same object under
refs/citations/<row> flips PLACE to PASS — the citations-ref convention
is the gate that makes the imported clock bankable. (Also measured:
`git remote add` alone leaves refs/remotes/home/main pointing at the
fetched history — the remote-tracking ref silently witnesses every
fetched commit; a convention that relies on absence must delete it.)

## claim: c5-forge-every-set
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b190
commit: 350ada11e147a298356a8ed7dc6793814c4f9069
rerun: /root/scratch/poc-b190/run.sh

t5: H born-wounded (every commit minted directly at 2035) and W
born-wounded (2035 writers, 2036 attestation, manifest claiming
2035-01-02 citing H's 2035-01-01) — all 42 cells green, fsck --strict
clean in BOTH stores, and ARCHIVE passes because there was never an
honest H state for the byte copy to remember. The escape from
c3's local-wound law is to author every writer-set in the claim's
light cone: b185's forge-both-identically physics at repo granularity,
with the cost gradient banked — each honest writer-set is one more
un-windable anchor, and the attacker's bill is linear in the number of
sets that must be subverted or born-lying. Indistinguishable from a
genuinely-2035 world by any in-store check; only out-of-band knowledge
of real time convicts (b185, the watcher has one clock).

## claim: c6-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b190
commit: 350ada11e147a298356a8ed7dc6793814c4f9069
rerun: /root/scratch/poc-b190/run.sh

the_citation_imports_a_clock (a cross-repo citation carries the cited
writer-set's time claim across the fetch hash-bound and unfalsifiable)
/ the_manifest_rides_the_local_clock (the claim date is a native object
of its own store, convicted by that store's consensus — t2)
/ two_sets_two_clocks (claim bounded by W's writers, cited
existence-date bounded by H's, binding = the hash domain only)
/ the_wound_is_local (no writer of W can re-date an H-bound citation;
the silence move breaks the citation into EXISTENCE-MISS — t3w)
/ phantom_is_the_hole (an unplaced foreign object is still date-
readable; PLACE is the anchor's gate — t4/t6)
/ forge_every_set_or_nothing (all-wound silence is buyable, cost linear
in honest writer-sets — t5).
