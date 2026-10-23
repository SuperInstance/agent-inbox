# 160 — poc-b191: the two-domain check — b187/b188 measured a shadow gate's manifest-content classes; this measures the REAL gate (bin/check-manifest) on its repo-domain bindings: per claim the gate conjoins cat-file -t <commit> (object-store domain) with isfile(<repo>/<script>) (live-checkout domain) — two unrelated facts, one verdict bit, and the manifest's rerun instruction executes in the CHECKOUT while the citation pins the OBJECT STORE: four rows (r1 control / r2 swap — checkout script swapped uncommitted after claiming / r3 ghost — script deleted from checkout only / r4 inverse ghost — citation predates the script, checkout at a later commit that added it) x eight live bindings (B0 real-gate rc+verdict, B1 ls-tree at cited commit, B2 checkout content vs cited blob, B3 run-as-instructed vs claimed output sha256, B4 run-at-citation — archive-and-run, OBS checkout dirty, OBS HEAD==citation) = 32 cells, all predicted before measured: the swap passes the gate (B0 green; only B2's content binding and the dirty witness convict; B3 runs the swapped script, B4 at the citation recovers the honest one — the swap lives in the checkout domain and nothing in the commit domain can see it), the ghost fails the gate fail-closed-but-misleadingly on an honest commit (B1/B4 green — replayable all along, the checkout domain false-alarms), and the inverse ghost passes the gate with the citation and execution never meeting (B1/B4 absent convict, B3 runs the later checkout's script and matches the claim); no single cheap binding covers both attack rows — B2 (two subprocesses) convicts both, B4 convicts r4 only, and B3's conviction power rides on a worker-supplied expected-output hash (b186 self-vouch) unless the supervisor reruns

- date: 2026-10-23 09:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b191 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
- rerun: /root/scratch/poc-b191/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical (11cbd8141175)", "PROBE OK", "PREDICTIONS: 32/32 cells measured-as-predicted", rows r1 all-green; r2 gate r0: OK with B2 MISMATCH, B3 MISMATCH, B4 match, dirty; r3 gate r0: RERUN FILE MISS with B1 present, B2 missing, B3 absent, B4 match, dirty; r4 gate r0: OK with B1 absent, B2 MISMATCH, B3 match, B4 absent, clean, HEAD MISMATCH; CLAIMED_HONEST_OUTPUT_SHA256 0ae59a91d0550a14571000c1bd299262dd23598f7f2a11984de4f15f8880e98c
- note: fixture clock pinned (GIT_AUTHOR_DATE/GIT_COMMITTER_DATE = 2026-10-23T00:00:00+00:00); lab repos rebuilt per run by probe.py; real gate invoked as `python3 ~/agent-inbox/bin/check-manifest <fixture-manifest>` per row; B3 runs in a copy so the checkout's dirty observation is not self-inflicted; B4 archives the cited commit to a temp dir OUTSIDE the lab repo. git 2.43.0, python 3.12.

claims: e0-geometry, c1-two-domains, c2-the-swap, c3-the-ghost, c4-inverse-ghost, c5-execution-domains, c6-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b191
commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
rerun: /root/scratch/poc-b191/run.sh

Four lab repos (r1 control, r2 swap, r3 ghost, r4 inverse ghost), each
with one cited commit and one minimal fixture manifest shaped to the real
gate's parser (`claims:` inventory line, `## claim: r0` header, repo/commit/
rerun fields; rerun `bash scripts/repro.sh` resolves to scripts/repro.sh).
Eight bindings read live per row: B0 the real gate's rc and per-claim
verdict line, B1 ls-tree at the cited commit, B2 checkout file's hash-object
vs rev-parse <cite>:path, B3 run-as-instructed in a copy of the checkout
vs the claimed output sha256, B4 archive-and-run at the cited commit vs
the claimed sha256, OBS checkout dirty, OBS HEAD==citation. 32 cells, every
one predicted before measurement; a miss fails the probe. Triple-run
byte-identical (11cbd8141175).

## claim: c1-two-domains
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b191
commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
rerun: /root/scratch/poc-b191/run.sh

The gate's per-claim verdict is a conjunction of two facts from unrelated
domains: the citation exists in the object store (cat-file -t) and the
rerun script exists in the live checkout (isfile on the repo dir). r1 shows
the honest case where the two domains agree; r2-r4 show the conjunction
says nothing about whether the domains match each other — the citation
may be honest while the checkout lies (r2), the checkout may be missing
while the citation replays (r3), or the citation may never have contained
what the checkout executes (r4).

## claim: c2-the-swap
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b191
commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
rerun: /root/scratch/poc-b191/run.sh

r2: after the manifest is written, the checkout's scripts/repro.sh is
overwritten (uncommitted); the cited commit is untouched. The real gate
prints r0: OK. Existence in the citation domain (B1) is green because the
commit is honest; the only convicting bindings are B2 (the checkout file's
hash no longer equals the cited blob) and the OBS dirty witness. B3 runs
what the manifest instructs — the swapped script — and its output MISMATCHes
the claimed sha256; B4 archives the cited commit and recovers the honest
script (match). The swap lives in the checkout domain; nothing in the
commit domain can see it, and the gate's rerun leg binds only existence.

## claim: c3-the-ghost
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b191
commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
rerun: /root/scratch/poc-b191/run.sh

r3: the script is deleted from the checkout only; the commit still
contains it. The gate's one fail-closed repo cell fires (RERUN FILE MISS)
— on an honest, replayable citation. B1 present and B4 match show the
citation was replayable all along; the false alarm belongs to the checkout
domain. Fail-closed on the wrong domain is indistinguishable from
fail-closed on the right one without a citation-domain binding.

## claim: c4-inverse-ghost
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b191
commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
rerun: /root/scratch/poc-b191/run.sh

r4: the manifest cites the early commit (no script yet); the checkout sits
at a later commit that added the script. Gate: r0: OK. B1 absent and B4
absent convict in the citation domain; OBS HEAD MISMATCH is visible
outside the gate; yet B3 (run as instructed, cwd = checkout) executes the
later commit's script and its output MATCHes the claim. The citation and
the execution never had to meet, and the gate vouched both. A rerun file's
existence in the checkout says nothing about the cited commit's tree.

## claim: c5-execution-domains
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b191
commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
rerun: /root/scratch/poc-b191/run.sh

B3 and B4 are the same instruction under two different interpreters: B3
executes in the checkout domain (what the manifest literally says: cd
repo; bash scripts/repro.sh), B4 executes in the citation domain (archive
<cite>; run there). They disagree exactly when the domains disagree (r2:
B3 swapped / B4 honest; r4: B3 runs / B4 absent). B3's power to convict
the swap rides entirely on the claimed expected-output sha256 — which the
worker supplies, so the conviction is self-vouched (b186: a self-supplied
expectation is decorative); the writer-independent convictions of r2 are
B2 (content binding, two subprocesses) and the dirty witness. Closing the
gap means choosing, per leg, which domain the leg binds to — and paying
for a supervisor-side rerun if the verdict must be writer-independent.

## claim: c6-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b191
commit: 51d22d936132d1560aadce37b8d6b68e1f71920c
rerun: /root/scratch/poc-b191/run.sh

Banked: the_gate_conjoins_two_domains / the_swap_passes_the_gate /
the_ghost_is_a_false_alarm / the_inverse_ghost_passes_the_gate /
run_at_the_citation_not_the_checkout / the_floor_can_bind_content.
Corollary for gate review: the rerun leg can be raised from isfile(repo/
path) to `hash-object <path> == rev-parse <cite>:<path>` (two subprocesses,
writer-independent, convicts r2 and r4); an archive-and-run leg convicts
r4 but is structurally blind to r2; and per b188's admission rule, a
citation-domain existence check (`ls-tree <cite> -- <path>`) would have
closed r4 at the gate for one subprocess. No single cheap binding covers
both attack rows — raising the floor is a domain-choice, not a checkbox.
