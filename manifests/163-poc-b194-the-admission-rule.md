# 163 — poc-b194: the admission rule — queue item (c) CLOSED: is "claim
carries a sealed deterministic closure" a bankable admission gate? Five lab
legs over six fixture rows (one work store W, pinned clocks, one lab bank L):
L1 admit-double-run (two archives of the cite, compare output shas), L2
closure-grammar (manifest `closure:` field, repo-relative, ls-tree-backed),
L3 cross-environment replay (b192 leg, environment toggled), L4 trace-closure
(strace %file vs toolchain whitelist), L5 chroot seal (archive + interpreter
copied in). 25 verdict cells, every one predicted before measurement.
rA volatile: L1 MISMATCH (time gate works), L3 raw MISMATCH. rB
unconditional /tmp leak: L1 MATCH (BLIND — admission env is the host), L3
present-env MATCH, L3 absent-env RUN-FAIL (fresh-host conviction), L4 LEAK
(exercised read traced). rC bare-tree chroot CANNOT-RUN (no interpreter — a
git tree is not a runnable closure); sealed honest MATCH; sealed leak
RUN-FAIL at admission DESPITE host leak present. rD projection: raw L1
MISMATCH (convicts honest-volatile), projected leg MATCH twice with
observably different outputs. rE1 sloppy honest (untracked dep,
under-declared closure): grammar ADMIT-OK, trace RUN-FAIL — denied at
admission. rE2 seeded: ADMIT-OK / LEAK-FREE / MATCH. rE3 env-guarded
conditional leak: zero syscalls at admission → LEAK-FREE; foreign-env replay
MISMATCH. 25/25 predicted-then-measured; battery triple byte-identical
in-probe and cross-run (whole log diff clean). Cost ~3.9s/pass (info only).

- date: 2026-10-23 11:50 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b194 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
- rerun: /root/scratch/poc-b194/run.sh
- expects: exit 0, "E0: triple byte-identical", "PROBE OK — 25/25 cells predicted-then-measured", rB L1 PRED=MATCH MEAS=MATCH, rB L3absent PRED=RUN-FAIL MEAS=RUN-FAIL, rC sealed-leak PRED=RUN-FAIL MEAS=RUN-FAIL, rE3 L4 PRED=LEAK-FREE MEAS=LEAK-FREE, rE3 L3env PRED=MISMATCH MEAS=MISMATCH
- note: fixture clocks pinned (GIT_AUTHOR_DATE/GIT_COMMITTER_DATE, epoch 2026-10-23T03:20:00+00:00, staged +30s); leak path /tmp/b194-leak/secret.txt toggled per row; rC chroot: python3.12 + ldd libs + loader symlink target copied link-relative (usrmerge /lib -> usr/lib bites cp --parents), seal-exec failure rc=127 kept distinct from python FileNotFoundError rc=1 so a seal bug cannot masquerade as a leak conviction; gate under test = none (lab legs in-probe; production gate-v3 delta = closure:/project: grammar fields, trace+seal stay verifier-side). git 2.43.0, python 3.12.3, strace 6.8. Push to github still blocked (https credential absent since 2026-10-21 03:15).

claims: e0-geometry, rA-time-gate, rB-space-seal-blind, rC-execution-environment, rD-projection-scope, rE-coverage-not-proof, rE1-closure-field

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b194
commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
rerun: /root/scratch/poc-b194/run.sh

Fixture: W (six commits, one per row: volatile ns-timestamp, unconditional
/tmp leak, volatile+projection, sloppy untracked dep, seeded dep,
env-guarded conditional leak; tools/run.py replaced each commit), L (lab
bank, one committed manifest per row). Leak toggle: /tmp/b194-leak/secret.txt
written/removed between legs. Environment toggle: LEAK_SRC env var unset at
admission, set for the foreign-env replay. Battery runs 3x in-probe with the
fixture rebuilt per pass, asserted byte-identical, and the pinned-clock
fixture reproduces the whole run log byte-identical across separate
invocations (diff clean).

## claim: rA-time-gate
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b194
commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
rerun: /root/scratch/poc-b194/run.sh

The admit-double-run is a TIME gate: two independent archive extractions of
a volatile claim (ns timestamp in output) MISMATCH — volatility is catchable
at admission. But it certifies NOTHING about any environment but its own
(next claim), and it convicts honest-volatile claims that a projection could
vouch (rD) — raw determinism is a property of bytes+environment together,
never of bytes alone.

## claim: rB-space-seal-blind
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b194
commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
rerun: /root/scratch/poc-b194/run.sh

The admit-double-run is blind in the SPACE dimension: on the unconditional
/tmp leak, L1 MATCHes twice identically (the host provides the file both
times) while the foreign-environment replay RUN-FAILs the moment the file is
absent. Admission's environment IS the host; a pass is a statement about
this host today. Admission is environment-relative — a replay verdict
without a declared environment is host-relative.

## claim: rC-execution-environment
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b194
commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
rerun: /root/scratch/poc-b194/run.sh

The seal is an execution environment, not a grammar. A bare git tree chroots
CANNOT-RUN (no interpreter inside — a git tree is not a runnable closure;
sealing is packaging, not git). With python3.12 + ldd libs + stdlib copied in
(loader symlink target resolved link-relative — usrmerge /lib -> usr/lib
bites cp --parents: the literal link text resolves via /lib64/../lib, so the
target must be copied at its /lib path, which realpath's /usr resolution
misses), the honest claim still MATCHes AND the leak claim RUN-FAILs at
admission EVEN WITH the host leak file present — the sealed /tmp is the
tree's own, empty. Engineering tell: a broken seal execs rc=127 while
python's FileNotFoundError exits rc=1; without distinguishing them a seal
bug masquerades as a leak conviction (observed live: seal-runs went BAD
while sealed-leak spuriously "passed").

## claim: rD-projection-scope
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b194
commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
rerun: /root/scratch/poc-b194/run.sh

Projection trades scope for determinism. On the volatile claim with the
manifest pinning a fixed-menu projection (strip-ts), the raw double-run
CONVICTS the honest claim (MISMATCH) while the projected leg MATCHes — twice,
with observably different raw outputs (different ns timestamps). The vouch
is exactly the projection's width: everything the projection discards is
outside the claim, including the difference between two honest runs. A
projection is an honest scoping device, not a lie detector — a lie that
matches the projected field is inside the vouch (b186 bytes-not-truth at
admission layer).

## claim: rE-coverage-not-proof
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b194
commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
rerun: /root/scratch/poc-b194/run.sh

The trace is coverage, not a proof. rB's unconditional leak is caught at
admission (LEAK — the exercised read is traced); rE3's env-guarded
conditional leak leaves ZERO syscalls at admission (guard never fires
without LEAK_SRC) → LEAK-FREE, and only the foreign-env replay with
LEAK_SRC set MISMATCHes. Dynamic analysis cannot see unexercised
conditionals — the hole is path coverage, the same physics as b185's
watcher-has-one-clock, now at the syscall layer.

## claim: rE1-closure-field
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b194
commit: 80a9c086cb7a036dac2e617c9bb83204dd3b5acd
rerun: /root/scratch/poc-b194/run.sh

The closure field converts sloppiness into admission denial. rE1 sloppy
honest (gitignored dependence, under-declared closure): the grammar leg is
blind (ADMIT-OK — declared paths exist, b187 class) but the trace leg
RUN-FAILs the admission run — the honest-but-sloppy are saved BEFORE
banking, where b192's replay could only convict after. rE2 seeded:
ADMIT-OK / LEAK-FREE / MATCH — the fix this points at (commit the
dependence) is the same fix b192 r5 measured. Every layer is honest
equipment; the deliberate liar rides every grammar (b187's floor law at the
admission layer) — conviction still ends at physics difference (b185).
