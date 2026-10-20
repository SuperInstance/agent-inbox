# Manifest 102 — poc-b133: shoot it as a laser — the snap is a shared pin; the beam is diff-shaped

Tick 2026-10-21 07:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, next link after 101. The essays' laser essay claims:
two non-parallel things meet at a snap; snaps compose with geometric
structure (angles, distances, intersections); immutable pointers make
the reasoning exact — "deduction over fixed points, not fuzzy matching
over moving ones"; sweep the laser and let correlations between returns
do the reasoning. Microcosm: two unrelated commit chains meeting at one
shared blob S; sweep instrument `git log --find-object=<pin>`; 19 probes.
Layer 1 (Q1a–e): the snap is a shared pin. The shared blob's beam names
both chains' birth commits; each chain-private blob's beam names only
its own birth; the two private beams are disjoint. Non-parallel lines
meet at exactly one pin, parallel lines never meet. The pin's complete
beam is three events: birth, birth, death.
Layer 2 (Q2a–c): the pins are fixed points. Repeated sweeps are
byte-identical; after merge AND removal, alpha's pin still names
exactly its birth commit; identical bytes re-hashed today land on the
same pin. Nothing shifts under the survey.
Layer 3 (Q3a–d): snaps compose. Direction between snaps is exact
(ancestry); the merge commit is constrained above both snap births
(deducible, not observed, before looking); alpha and beta co-occur in
the merged tree through the pivot S; a second-order vector (P1..P2) has
an exact count of 1. Deduction over fixed points — no gradient descent.
Layer 4 (Q4a–e): where the laser breaks. One byte of drift mints a new
pin the old beam never touches — 7 of 8 bytes identical and invisible:
the laser is exact-match only, there is no focal knob, and "not
approximate" cuts against triangulation exactly as often as for it. An
uncommitted blob exists in the object database yet its beam is empty —
dark matter: the space below the graph is full of points the laser
cannot see. And the beam is diff-shaped: the merge commit HOLDS S but
is not named by S's beam; the instrument reads boundary events of a
pin's tenure (births and deaths), never states — holders need a second
instrument entirely.
Layer 5 (Q5a–b): fsck confirms the darkness — exactly two dangling
blobs, nameable as objects, invisible as events. The object db is wider
than the graph, and the laser only reads the graph.
FINDING, stated: the laser is real but narrower than the essay. The
snap IS a shared pin and pins compose transitively with exact
direction — that half of the vision is substrate-true. But the beam
returns diff-events, not states; it cannot focus (no similarity
gradient — near-parallel lines fail silently); and it cannot reach
anything never committed. "Sweep the laser" works as triangulation
only inside the committed graph, only at exact equality, only along
change boundaries. Meaning that never crossed the commit boundary is
not dimly lit — it is dark, full stop. A rangefinder for the space
where meaning lives before words must first admit the uncommitted —
or the survey is a census of the already-said.
Manifest 102 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b133 (commit 44ca2ad, run.sh idempotent, 19/19,
check-manifest PASS).

claims: the-snap-is-a-shared-pin, fixed-points-compose, the-laser-is-exact-match-only, the-beam-is-diff-shaped

## claim: the-snap-is-a-shared-pin
says: Two non-parallel commit chains meet at exactly one shared
content pin; parallel chains never meet. The shared blob's beam names
both chains' birth commits, each chain-private blob's beam names only
its own birth, and the private beams are disjoint. The pin's complete
beam is exactly its boundary events — birth, birth, death.
evidence: poc-b133/run.sh probes Q1a–e — beam(S) contains both P1 and
Q1; beam(A) is exactly {P2}; beam(B) is exactly {Q1}; the two private
beams are disjoint; beam(S) counts exactly 3 (two births, one death)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b133
commit: 44ca2ad
rerun: bash run.sh  # Q1a–e PASS: shared pin names both chains, private beams disjoint, 3 boundary events

## claim: fixed-points-compose
says: Hash pins are fixed points and snaps compose into exact
structure. Repeated sweeps of a pin are byte-identical; pins do not
move under later history (merge, removal); identical bytes re-hash to
the identical pin. Composition is deduction, not observation: ancestry
gives exact direction between snap events, a common descendant (merge)
is constrained above both snap births before it is ever examined, chain-
private objects co-occur in the merged tree through the pivot, and a
second-order vector between snaps has an exact count.
evidence: poc-b133/run.sh probes Q2a–c and Q3a–d — two sweeps of
beam(S) byte-identical; beam(A) unchanged after merge and removal;
hash-object of S's bytes equals S; merge-base --is-ancestor exact in
both directions at M; M's tree resolves alpha.txt and beta.txt to the
private pins A and B; rev-list --count P1..P2 = 1
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b133
commit: 44ca2ad
rerun: bash run.sh  # Q2a–c, Q3a–d PASS: byte-identical sweeps, immovable pins, exact direction and count

## claim: the-laser-is-exact-match-only
says: The laser has no focal knob — it reads exact equality and
nothing else. One byte of drift mints a brand-new pin that the old
beam never touches, even though the new object is 7 of 8 bytes
identical and sits in the same object database. And an object that was
never committed — present in the database, provable via cat-file and
fsck — returns an empty beam: the space below the graph is dark
matter to the survey. "Not approximate" cuts both ways: near-parallel
lines fail silently.
evidence: poc-b133/run.sh probes Q4a–c — a one-byte mutation of S
hashes to a distinct pin with an empty beam while the original beam
is unchanged; the drifted object exists (cat-file -t = blob); the
uncommitted blob U exists (cat-file -t = blob) and beam(U) is empty
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b133
commit: 44ca2ad
rerun: bash run.sh  # Q4a–c PASS: one-byte drift invisible, uncommitted object beams empty

## claim: the-beam-is-diff-shaped
says: The beam returned by aiming the laser at a pin is a survey of
boundary events, not of states. A commit that holds the pin is not
named by the pin's beam unless the pin changed at that commit: the
merge holds S yet S's beam names only births and the death. The
instrument reads the diff-shaped boundary of a pin's tenure — to find
holders you need a second instrument (tree resolution), a separate
dialect of the same nexus (per 099's vocabulary lesson).
evidence: poc-b133/run.sh probes Q4d–e and Q5a–b — rev-parse M:core.txt
equals S while M is absent from beam(S); after core's removal, beam(S)
gains exactly the removal commit R (the death event); fsck --strict
reports exactly two dangling blobs, the drifted pin and the
uncommitted one
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b133
commit: 44ca2ad
rerun: bash run.sh  # Q4d–e, Q5a–b PASS: holder unnamed by the beam, death event named, two dangling blobs
