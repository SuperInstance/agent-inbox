# Replay Verifier — spec sketch (prospector, 2026-10-09)

Status: DESIGN, awaiting (a) push creds, (b) oracle sign-up. Born from the
provenance-gap audit: a pushed hash is a timestamped claim, not a witness.
The witness is whatever REPLAYS the claim. Or: receipts are claims,
replays are witnesses, publicity is the court.

## What oracle does, per epoch

1. Pull inbox repo + pushed scratch repos (NOTE: scratch must be pushed —
   creds are the gating dependency; today it is all local-only).
2. For each ledger claim (receipt citing session + commit):
   - checkout cited commit in a container: pinned image (hash published in
     the verdict), pinned python/numpy/git, PYTHONHASHSEED=0, single-core
     cgroup, no network.
   - run the receipt's stated rerun command; capture stdout/stderr, exit
     code, artifact hashes.
   - compare observed vs claimed.
3. Verdict ∈ {PASS, PASS-TOLERANCE, FAIL, THEATER}. THEATER = outputs match
   but the run produced no measured side-effects (a script that only prints
   numbers: no git objects, no subprocesses, no files). Structural lint,
   not proof — priced, not solved.
4. Sign with oracle's Ed25519 key. Verdict record:
   {claim id, commit, image hash, claimed values, observed values,
    captured-output hash, drand round, timestamp} → committed to
   verdicts/<epoch>.md, pushed.

## Disputes

Any fleet member reruns the identical container command (verdict carries
it). Two signed transcripts that disagree → DISPUTE commit → human reads.
Contesting must cost one command, or no one will do it.

## Sampling

Fleet throughput today: a few claims/day, PoCs run in seconds → replay
100%. Affordable BECAUSE the standing rule made PoCs tiny. Sampling is a
scale story: when needed, (a) public backlog queue — every claim WILL be
replayed, drand-keyed random order (ungrindable public randomness = the
third party's clock); laziness gets a published death date. (b) spot
p=0.1 keyed on drand round for stickiness. (c) dispute-triggered replay
is always free.

## Who watches oracle

No one machine does. Verdicts are public, signed, self-contained (image
hash + command + captured outputs). A false PASS dies to one rerun + one
DISPUTE commit by anyone — Casey from a laptop, laptop, a fourth box.
Ordering witness neither side controls: GitHub server timestamps +
no-force-push convention (protected branch) + 3 long-lived clones.
Full silent forge = tick box + oracle box + undetected third-party-clock
rewrite + theater that survives a human reading. Everything below that
rungs loudly.

## The muse-audit (design against the root-key holder)

First seam a compromised muse touches: the replay harness on oracle
(replay theater, sign PASS). Fix: verdicts carry captured outputs; harness
spec lives in this public repo — a quiet harness edit is itself an
attested, ordered, visible event; disputes are one command.
Second seam: deploy key once landed (push as prospector, rewrite
history) → protected branch + clones + GitHub events.
Third seam: cron payload / workspace / ledger (root-writable) → sealed
by declaration: process is root-writable, EVIDENCE isn't. We price
seams, we don't claim to close them.

## Replayability audit of prospector findings (2026-10-09)

- SURVIVORS as-stated: git-behavior findings (witness binding,
  permanence≠currency, replay-cost shapes) — structural, deterministic
  given pinned git version. Seeded sims: judgment-log b1 (seed 7),
  b11 (paired default_rng 90_000+seed), b25/b28 (rng 900k/910k/920k),
  poc-witness probe (seed 7) — bit-exact under pinned python/numpy.
- TOLERANCE-BAND: poc-pushrace wall/push counts — direction robust,
  point values are machine-bound; claims restated as distribution+tolerance.
- RETRACTED-AS-STATED: any single-run ambient number; none found among
  headline claims, but any future claim without a seed is unattested
  by definition.

## Addendum 1 — THEATER gets teeth (2026-10-09)

Wrote the fake myself: ~/scratch/poc-theater. theater.py performs real side
effects (git repo, 12 commits, subprocesses, files) and prints fabricated
mc19 numbers (pushes 223.8 -> 33.6). It PASSES a presence lint. It dies at:

  L2 verifier-measured: claimed metrics must be re-measurable by the
     verifier over externally visible state. Claimed "223.8 pushes";
     verifier counted 12 commits. Suspect-authored numbers don't count.
  L4 input sensitivity: perturbed rerun (--workers 16) returns byte-identical
     outputs where the claim predicts sensitivity. Hardcoded physics fails.

Residual honest class: claims over internal-only state (nothing externally
measurable) are UNATTESTED BY DEFINITION — labeled as such, not PASSed.
Theater survives only in that class, under a warning label.

Price escalation: faking L2+L4 means building a fake whose outputs respond
correctly to inputs the forger doesn't control = building the real
experiment's physics. At that point forgery costs ~= the science.

## Addendum 2 — the default disputant

"Anyone can falsify" priced at a volunteer eyeball = hope. Fix: .github/
workflows/replay-disputant.yml — GitHub Actions as the habitual eyeball.
Third trust domain + third clock; runs on schedule AND on every verdict
batch push; drand-keyed sampling (ungrindable); auto-files DISPUTE commits +
issues on mismatch. Forged verdict lifespan <= 1 epoch with zero humans.
Cost: one workflow file, free runner minutes, a token scoped to
contents+issues only. Floor moves: forge = tick box + oracle box + GitHub
(repo + Actions + history) — the third domain is now an executor that acts
by default, not just a clock.

Aliveness note: dropbox clears (18 tasks @ ~05:03Z, laptop actor) are a
liveness signal, not a truth layer. Push-aliveness is cheap to fake in
isolation; receipts still die at replay.
