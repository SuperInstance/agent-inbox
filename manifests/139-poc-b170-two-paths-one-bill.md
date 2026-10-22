# 139 — poc-b170: two paths, one bill — b159's forgery and b169's indigenous fold meet in one cruft pack; no in-store signal tells them apart

- date: 2026-10-22 14:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b170 (own git repo)
- commit: f9f3aef6885f5128050155765840e5cf580aa62a
- rerun: /root/scratch/poc-b170/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS (E0=True c1=True c2=True c3=True)"
claims: e0-two-paths-one-pack, c1-zero-discriminators-of-nine, c2-carry-entries-pack-mtime-diverges, c3-kill-together-control

## claim: e0-two-paths-one-pack
repo: /root/scratch/poc-b170
commit: f9f3aef6885f5128050155765840e5cf580aa62a
rerun: /root/scratch/poc-b170/run.sh

The composition house: L(300 fat blobs, pack honestly utime'd 60d —
the b169 writer-absent laundering feedstock) plus doses Y1(200) and
Y2(400) minted this session (legit young mass), driven by three
shipped incremental-repack fills and one `maintenance run --task=gc`
(repack -d -l -q --cruft --cruft-expiration=2.weeks.ago). Result: ONE
cruft pack holding all 900 unreachable objects with exact cohort
counts (L 300/300, Y1 200/200, Y2 400/400 located via .idx
positions), fsck unreachable 900, per-cohort .mtimes median age
0.00d. The artifact b159's writer-forged bill produces and the
artifact b169's indigenous fold produces are the same object: one
pack, one bill, all entries young. (House geometry is b169 c2's OM
house, proven walk-order-invariant there; L-honest-age read as 60d
at mint.)

## claim: c1-zero-discriminators-of-nine
repo: /root/scratch/poc-b170
commit: f9f3aef6885f5128050155765840e5cf580aa62a
rerun: /root/scratch/poc-b170/run.sh

Nine in-store artifacts enumerated as candidate cohort
discriminators; zero discriminate. (1) .mtimes per-object entries —
the store's ONLY per-object clock: L's entry set equals Y1's entry
set EXACTLY (both cohorts ride fold-product f2's pack mtime into
the cruft repack — the honest-60-day laundered mass and the
legitimately young mass are timestamp twins at uint32-second
resolution), and entry(L) >= entry(Y2) for every LxY2 pair (pile
P2 mints before round 2's fill, program order) — the laundered
mass is tied-freshest in its pack. (2) Pack stat mtime: one value
shared by all 900 objects. (3) .idx: byte-exact v2 structural
layout (8 + 256*4 + n*20 + n*4 + n*4 + 40 for n=900), no time
fields. (4) .midx: absent post-gc (and the pinned chunk set
PNAM/HOIDF/OIDL/DOIDL/OOFF/DOOFF carries no time chunk anyway,
b167). (5) fsck --unreachable: 900 lines, no epoch-like token.
(6) cat-file --batch-check: exactly (sha, type, size) for L and Y
samples. (7) verify-pack -v: no token >= 1e9 in any object row.
(8) loose residue: 0 loose object files — no side-channel mtime
stash. (9) count-objects -v: loose count 0, aggregate-only fields.
Resolving power vs window: the bill resolves 1 second; the gate
window is 1,209,600s; the launderer needs to win by one second and
here wins by zero. Finding: the two paths to a young bill —
writer-present forgery (b159) and writer-absent indigenous fold
(b169) — are one path in the store's physics.

## claim: c2-carry-entries-pack-mtime-diverges
repo: /root/scratch/poc-b170
commit: f9f3aef6885f5128050155765840e5cf580aa62a
rerun: /root/scratch/poc-b170/run.sh

Shift every .mtimes entry -10d (bill forgery, b159 mechanism) then
gc again: entries carried VERBATIM into the rewritten cruft pack
(b158 c4 CARRY reproduced at cohort level) — all three cohorts
alive, per-cohort median 10.0d (int==10) — while the pack FILE's
mtime is rewritten to the repack's wall clock (age 0d). After every
expiry the pack is younger than its own bill; a reader trusting
pack mtime over entries reads the janitor's hand, not the mass's
history. The divergence is structural: the bill ages, the wrapper
renews.

## claim: c3-kill-together-control
repo: /root/scratch/poc-b170
commit: f9f3aef6885f5128050155765840e5cf580aa62a
rerun: /root/scratch/poc-b170/run.sh

Shift the bill another -10d (entries ~20d, past 2.weeks.ago) then
gc: L and Y die in ONE act — fsck unreachable 0, no pack locates
any member of either cohort, exactly one pack remains (reachable
tip), repo intact. The kill-together control: at no point in the
sequence did any in-store read separate the laundered from the
legitimately young, in life (c1) or in death (c3). The janitor
cannot certify a mass is old any more than it can certify one is
young. Freshness on the shipped machinery is not a security
boundary in either direction; the only counters remain out-of-band
(a pinned bill-hash witness, or age gates treated as advisory —
b160's conclusion, now closed on the composition side).
