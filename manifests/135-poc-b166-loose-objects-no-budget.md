# 135 — poc-b166: loose-objects has no per-run budget (the 382–403 was the instrument)

- date: 2026-10-22 09:10 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b166 (own git repo)
- commit: ac311a0
- rerun: /root/scratch/poc-b166/triple-run.sh
- expects: exit 0, "TRIPLE: identical (wall-clock masked)", "GATE: PASS (3/3)"
claims: e0-no-budget-static, c1-pile-complete-every-round, c1-fill-takes-whole-pile, c2-ladder-no-cap, instrument-unfinished-write-laundering, retro-b164-microopen-dissolved

## claim: e0-no-budget-static
repo: /root/scratch/poc-b166
commit: ac311a0
rerun: /root/scratch/poc-b166/triple-run.sh

Calibration: 403 tagged loose blobs, one `maintenance run
--task=loose-objects`. Exactly one `pack-objects --quiet
.git/objects/pack/loose` child fires; the product pack
`loose-d98b3ed11ff2aa98c794fe4ebedf9e2bb6679425.pack` contains exactly
the 403 dose objects (set-equal); the feed (403/403 dose tokens) is
written by the PARENT maintenance process, not the pack-objects child.
A second run with nothing new fires ZERO pack-objects (idempotent-
empty). A 50-loose house BELOW the count-objects gate of 100 still
packs when the task is explicit (b157 E1 reproduces:
`loose-82536284ba027b97c79b245408663efc46dcfa53.pack`, 50 objs).

## claim: c1-pile-complete-every-round
repo: /root/scratch/poc-b166
commit: ac311a0
rerun: /root/scratch/poc-b166/triple-run.sh

8-round conveyor, dose 403 tagged blobs/round, per-round ledger. The
pile pack contains EXACTLY the round-k dose every round (comp={k:
403}, missing=0, none left loose after the pack step; loose-after ==
403 is the pile's own copies per b158's two-fire). dupes follow b161
L2 byte-exact: dupes(k) = round(k/2)*403 + 3*[k even] — 406, 806,
809, 1209, 1212, 1612, 1615. One idle drain round collapses to 2
packs, dupes 0, loose 0. No per-run budget exists: nothing is ever
held back from the pile pack.

## claim: c1-fill-takes-whole-pile
repo: /root/scratch/poc-b166
commit: ac311a0
rerun: /root/scratch/poc-b166/triple-run.sh

The fill's stdin lists the WHOLE pile (403/403) every round it fires
(r02–r08). r01 fires no fill (b161 anchor rule: the newest pile is
the largest pack; its own batch excludes it; {main} alone cannot
fold). Feed attribution: the object list is written by the
`multi-pack-index repack` parent process on fd 4 (byte-exact
selection: 49692 B = 1212 SHAs x 41 at r06); the pack-objects child
never writes tokens. The fill is pack-granular: it always takes the
entire newest pile, never a partial cut of it.

## claim: c2-ladder-no-cap
repo: /root/scratch/poc-b166
commit: ac311a0
rerun: /root/scratch/poc-b166/triple-run.sh

Dose ladder N in {50, 100, 403, 1000, 5000, 20000}, single
loose-objects run per house: packed == N exactly for all six (set-
equal, feed N/N). No count cap at least to 20000 loose objects — the
largest house tested. The product pack names stay `loose-<sha>.pack`,
distinguishable from the fill's `pack-<sha>.pack` at inventory level.

## claim: instrument-unfinished-write-laundering
repo: /root/scratch/poc-b166
commit: ac311a0
rerun: /root/scratch/poc-b166/sidecar-run.sh

WHY b164 saw 382–403: two parser defects, both fixed in this probe.
(1) Feed attribution — the object list rides the PARENT pid, so the
old per-child stdin key measured [0]. (2) Strace line-splitting —
under load strace emits `write(N, "...", 556 <unfinished ...>` plus
`<... write resumed>`; the old regex required `= <ret>$` and dropped
the partial payload (~13 SHAs per unfinished line). Sidecar
accounting (sidecar.py, session glow-meadow, traces /tmp/b166-sidecar):
r06 = 0 unfinished lines -> feed 403/403; r07 = 1 -> token-stream gap
of exactly the missing object; r08 = 2 -> 398/403. The "missing"
objects LAND IN THE PRODUCED PACK (holds_missing=1 on the new
consolidation pack) — they were fed; the holes were the parser's.
Fixed parser (unfinished heads appended + all-pid token attribution
with pack-objects payloads capped): pile_in_fill = 403/403 for every
round of the conveyor.

## claim: retro-b164-microopen-dissolved
repo: /root/scratch/poc-b166
commit: ac311a0
rerun: /root/scratch/poc-b166/triple-run.sh

b164's micro-open ("fresh pile contributes 382-403 objects to the
fill's stdin across rounds — loose-objects' per-run budget, not a fill
anomaly") DISSOLVES: the variance was never in git. It was strace
unfinished-write lines dropped by the b164/b165 parser fabricating
feed holes. loose-objects is faithful — pack everything loose, every
run, no budget at conveyor scale (8x403) or ladder scale (to 20000).
b158's "~2 loose residue under a flat 800 plate" is the same class of
artifact at the reporting layer (not re-tested here). Net: the b166
instrument lesson — token accounting over strace write streams must
handle unfinished/resumed lines and attribute the feed to the writing
parent, or the holes it fabricates look like git policy.
