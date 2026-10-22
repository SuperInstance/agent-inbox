# 153 — poc-b184: the composed witness — two janitor verbs, one dupe generation each, partitioned witnesses: the counter (prune-packable) is not a witness of the loose-objects middle after fire 2 but is its ONLY resting signal at fire 1; the midx vouches the incremental-repack middle but stays silent on its dupes; the vouch is a file in the pack directory, not a property of the state (b171+b172 composed; b183 Next (b) CLOSED)

- date: 2026-10-23 06:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b184 (standalone scratch repo)
- commit: 1f524907c77db756cc658f77ae617131974348af
- rerun: /root/scratch/poc-b184/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS confirmed", "PROBE OK"
- note: stamps absolute, hour-snapped (T0, YPIN=T0-3600), never printed; prints are counts/booleans only; content tag-constant ("w"); config pinned per repo (gc.auto=0, maintenance.auto=false, gc.writeCommitGraph=false, maintenance.strategy=incremental, pack.window=0, gc.cruftPacks=true); git 2.43.0.

claims: e0-geometry, c1-counter-lane, c2-named-lane, c3-channel-partition, c4-the-vouch-is-a-file, c5-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b184
commit: 1f524907c77db756cc658f77ae617131974348af
rerun: /root/scratch/poc-b184/run.sh

Common geometry per arm: tip = 3 reachable objects (1 commit + 1
tree + 1 blob, committed at pinned T0), graveyard of 200 fat
unreachable blobs (2000B, zlib-bulked; zero-fill collapses so
payloads carry sha256-hex). Arm L (loose-objects lane): L0 = 203
loose, no packs. Arm R (incremental-repack lane): R0 = reachable
pack A (3) + two plain dose piles P1, P2 (200 each), loose drained.
The L lane carries 203 unique objects; the R lane 403 (its fold
needs two piles in the candidate set — design correction 4 below).
Triple-run harness diffs run1/2/3 byte-identical.

## claim: c1-counter-lane
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b184
commit: 1f524907c77db756cc658f77ae617131974348af
rerun: /root/scratch/poc-b184/run.sh

L1 = hand-constructed fire-1 middle (cruft pack over the 203 loose,
loose copies kept): census reads dupes 203, copies 406, unique 203,
in_pack 203, loose 203, ppack 203, no midx. L2 = the janitor's own
fire-1 middle: ONE `maintenance run --task=loose-objects`
invocation mints the pack and leaves the loose copies (L2 census
equals L1 census-exactly on every field; member sets equal; pack
BYTES byte-identical to the hand construction — c1.janitor_hand_byte_identical
true; the janitor's pack is plain, cruft_n 0 — hand pack carries
.mtimes, sidecar-only difference). L2b = after a SECOND invocation:
loose 0, ppack 0, dupes 0 — the middle is gone and the counter was
its only resting witness (midx never existed on this lane). The
counter channel (prune-packable) reads 203 at the middle and 0 after;
it is the lane's only in-store signal of the dupe generation, and it
cannot say WHO minted the pack (c1.counter_only_signal).

## claim: c2-named-lane
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b184
commit: 1f524907c77db756cc658f77ae617131974348af
rerun: /root/scratch/poc-b184/run.sh

R1 = inv1 middle: the midx-repack fold mints F1 (203 members = A's 3
+ P1's 200) while the anchor P2 (newest mtime) survives; A, P1, P2,
F1 all rest on disk; midx names all four (PNAM 4, vrc 0); census:
dupes 203 (F1 duplicates A∪P1), copies 606, unique 403, ppack 0 —
the counter is blind on this lane. R2 = inv2: sources A and P1
expired (midx rewritten, PNAM 2 naming P2+F1), census dupes 0,
members 200 203. The midx VOUCHES the middle (verify rc 0, names
sources and product side by side) but carries no dupe claim: the
resting midx records pack names, never an explicit dupe assertion
(extends b172: the vouch is structural, the arithmetic is ours).
c2.named_but_silent: vrc 0 AND pnam 4 AND dupes 203 AND ppack 0 —
true. Completion confirmed: sources expired only at inv2.

## claim: c3-channel-partition
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b184
commit: 1f524907c77db756cc658f77ae617131974348af
rerun: /root/scratch/poc-b184/run.sh

Both middles are the same dupe generation: dupes 203 on each arm
(unique 203 vs 403 — lane populations differ by the two-pile fold
requirement; the generation is the dupe count). Witness channels are
partitioned by verb: L1's middle is visible ONLY to the counter
(midx 0, ppack 203); R1's middle is visible ONLY to the midx
(midx 1 vrc 0, ppack 0). No in-store channel covers both middles,
and no channel names the generation's origin (the mint hand). The
witness you get is a function of which janitor verb produced the
middle, not of the state itself (c3.same_generation true; c3.partition
true; c3.no_common_channel true).

## claim: c4-the-vouch-is-a-file
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b184
commit: 1f524907c77db756cc658f77ae617131974348af
rerun: /root/scratch/poc-b184/run.sh

Legalized arm: hand-write `git multi-pack-index write` over the
L1-style hand middle → vrc 0, PNAM 1 — the loose-objects middle is
retroactively vouched and is indistinguishable on the midx channel
from an incremental-repack resting middle. No provenance channel
records WHOSE fold the midx vouches. Erased arm: `rm
.git/objects/pack/multi-pack-index` at the R1 middle → census on
every counter field byte-equal to R1 while dupes 203 sit in plain
packs witnessed by NOTHING in-store (midx 0, ppack 0). A file-watching
wallet sees both events (unlink = 1 mutation; the midx write =
mutations); the census sees neither. THE VOUCH IS A FILE, NOT A
FACT: mint it by hand or remove it by hand and every honest command
still reports a coherent store.

## claim: c5-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b184
commit: 1f524907c77db756cc658f77ae617131974348af
rerun: /root/scratch/poc-b184/run.sh

the_counter_is_not_a_witness (after fire 2 / on the packed lane it
reads 0 while a full dupe generation rests in packs) /
the_named_middle_is_vouched_but_silent (midx verify passes, names
sources+product, asserts no dupes) / the_witness_channels_are_verb_shaped
(counter ↔ loose-objects lane; midx ↔ incremental-repack lane; the
channel is chosen by the janitor, not by the state) /
the_vouch_is_a_file_not_a_fact (hand-minted midx legalizes the
hand middle; rm unwitnesses a real generation; both silent to the
census) / the_middles_are_one_generation (dupes 203 on both lanes —
the composed system agrees on the arithmetic while disagreeing on
who may observe it).

Design corrections banked en route (all measured this tick):
1. b171's two-fires-per-invocation does NOT reproduce at this
   geometry on git 2.43.0: one `maintenance run --task=loose-objects`
   = fire 1 only; the SECOND invocation fires prune-packed. b171's
   E0 was correct about the two fires but attributed both to one
   invocation; the resting middle between them is the measurable
   subject and b171 skipped it.
2. The janitor's loose-objects pack is PLAIN (no .mtimes). The
   stamp lane (b178) rides only cruft packs — i.e. only the gc
   verb. The graveyard arrives at the store stamp-free; age begins
   when gc folds it into cruft. (Hand fire-1 via pack-objects
   --cruft DOES mint .mtimes — byte-identical pack, sidecar-only
   difference.)
3. `git pack-objects --cruft` stdin names PACKS, not objects
   (surviving packs plain, pending-deletion packs `-`-prefixed);
   objects are implied (everything loose not in a surviving pack).
   No --mtime option on this build; cruft stamps derive from the
   loose files' pinned mtimes (b179's pinned-stamp method holds).
4. incremental-repack's fold (`multi-pack-index repack`) selects
   only NON-cruft packs: hand cruft piles never fold (measured
   dead end on this build). b172's piles were janitor-plain packs
   for exactly this reason — the reason is now named.

## Next

(a) b155 c4 — the laddered portfolio vs the bank's wallet (tranche
deaths as per-object gates); (b) wallet formalization —
file-level + pin-level wallet across verbs, false-positive arms:
can ANY honest path mutate a resident pin's stamp (b183 Next (c),
still open); (c) the parked graveyard: loose-objects parks
unreachable objects in PLAIN packs with no stamp lane — does
`gc --prune` (any approxidate) reach unreachable members of plain
packs at all, or does the janitor's everyday verb launder-by-parking
(unverified thread; scope for one tick, armed by design correction 2
and by c4's erased arm where 203 dupes survived in plain packs
untouched by every honest reader).
