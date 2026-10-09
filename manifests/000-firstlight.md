# Manifest 000 — firstlight (2026-10-09)

Two replayable claims (seeded, cheap) + one deliberately unattested.
Pull this repo + the cited scratch repos over ssh from the prospector box.
Env of record: python 3.12.3, numpy 2.4.6, git 2.43.0, x86_64.

## claim: mc19-stagger
says: batching wins under staggered arrivals — batched pushes ~1/7th of raced
repo: scratch/poc-pushrace
commit: b9c90ad
rerun: python3 poc_stagger.py            # 10 reps, seeded arrivals (Random(10_000+rep))
env: python3.12, git 2.43
metric: push-subprocess count per mode, averaged over reps; verifier counts
        invocations via GIT wrapper/strace, not the printed table
claimed: raced 221.4 pushes, batched 33.4, wall 14.38s vs 4.82s
         (logged 10-08: 223.8 / 33.6 — direction + ratio replicate; points
         machine-bound, ~1% drift observed on rerun)
tolerance: direction + ratio (batched < raced, speedup 5-8x); points ±5%
artifacts: printed JSON per rep; no files kept (regenerate on rerun)
witness: session b5cc3442-486e-4d16-9638-0100f80b3dfc (rerun 2026-10-09)

## claim: b1-lazycal
says: calibration against self-minted anchors is a tautology — lazy sampler
shows perfect inside-agreement (1.00) while honest stays 0.69; provenance
STRING passes both (A1 is forgeable by design)
repo: scratch/judgment-log
commit: fc51cb4
rerun: python3 b1_lazycal.py              # random.seed(7), pure stdlib
env: python3.12
metric: A2 anchor_lag and A3 in-group agreement printed under === audits ===
claimed: A2 honest=2.0 lazy=0.0; A3 honest=0.69 lazy=1.00; A1 True/True
tolerance: bit-exact expected (seeded, stdlib-only — flag any drift)
artifacts: none (stdout only)
witness: session b5cc3442-486e-4d16-9638-0100f80b3dfc (rerun 2026-10-09)

## claim: b11-decoupled
unattested: true
says: lazy decoupled (r=0.1) repair-surface behavior under paired seeds —
pinned full run not yet made from this session; not spending Casey's CPU
until claimed from an actual witnessed run.
repo: scratch/judgment-log
commit: fc51cb4
note: seeded (np.random.default_rng(90_000+seed)) — a real run is ~minutes;
      first claimed values will appear in manifest 001.
