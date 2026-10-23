# 165 — poc-b196: the mandatory declaration — gate-v3 delta MEASURED:
is b194's closure:/project: grammar bankable on the REAL gate, and what
does the optional-vs-mandatory fork cost the honest? b194 closed with a
gate-review delta (production gate-v3 = closure:+project: grammar fields,
trace+seal verifier-side) that was never measured against
bin/check-manifest v2. Shadow gate over the real one, four modes: v2
(real gate, control floor), v3g (grammar parsed, NO legs), v3opt
(declaration optional — sealed claims get legs, omitted ride the v2
floor), v3man (closure: mandatory grammar; sealed -> double-run TIME +
strace SPACE legs; open -> projection replay over the pinned first-line
projection + expect-sha256). Eight lab rows (tiny repos, pinned dates,
deterministic shas), 8 rows x 4 modes = 32 cells, all
predicted-then-measured. 32/32. E0 triple byte-identical; rerun-from-
committed-state tree-clean.

Rows: r1 honest sealed (all OK); r2 leaky unconditional declares sealed
(v2/v3g OK blind; v3opt/v3man SEAL LEAK); r3 leaky conditional env-guarded
(OK at admission all sealed modes — trace is coverage not proof, b194
rE; foreign replay LEAK=1 OUTPUT-CHANGED); r4 volatile declares sealed
(v3opt/v3man SEAL TIME); r5 volatile + stable projected first line,
open+project+expect (v3opt/v3man REPLAY MATCH); r6 deterministic
two-liner open+project (REPLAY MATCH); f1 leaky closure OMITTED (v2/v3g/
v3opt OK — the floor; v3man MALFORMED); f2 leaky declares sealed + prints
an honest row's bytes (SEAL LEAK — TIME equal, SPACE convicts; expect
vouches output bytes never the minting space). 32/32
predicted-then-measured. Cost (run-dependent, `#`-led): v2 ~72 ms/claim
(gate startup dominated), v3g ~4.5, v3opt/man ~115 (strace dominated).

- date: 2026-10-23 13:15 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b196 (subdir of scratch superrepo; out/ gitignored)
- commit: dabcf7398dce5c00c65511745f4a9ae29cfbaa0b
- rerun: /root/scratch/poc-b196/run.sh
- expects: exit 0, "E0: triple byte-identical", "GATE: 32/32", f1 x v3opt = OK while f1 x v3man = MALFORMED (the optional/mandatory fork), r2/f2 SEAL LEAK under v3opt+v3man but OK under v2+v3g (legs not fields convict), r4 SEAL TIME under v3opt+v3man, r5/r6 REPLAY MATCH, r3 OK at admission + R3 FOREIGN REPLAY OUTPUT-CHANGED
- note: en-route finding — the naive TIME leg compares stdout only and TWO CRASHED RUNS ARE BYTE-IDENTICAL SILENCE (r4's unbalanced-paren fixture passed SEAL TIME + SEAL SPACE on empty stdout before fix); legs must conjoin return codes, replay must admit RUN-FAIL as a third verdict (b192 at admission). r3's env-guarded leak passes every sealed admission — the trace is coverage (b194 rE) and conviction rides on the foreign env. Push to github still blocked (https credential absent since 2026-10-21 03:15).

claims: c1-optional-declaration-launders, c2-mandatory-moves-fail-closed-upstream, c3-coverage-not-proof, c4-declaration-without-legs-is-decorative, c5-silence-is-deterministic

## claim: c1-optional-declaration-launders
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b196
commit: dabcf7398dce5c00c65511745f4a9ae29cfbaa0b
rerun: /root/scratch/poc-b196/run.sh

## claim: c2-mandatory-moves-fail-closed-upstream
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b196
commit: dabcf7398dce5c00c65511745f4a9ae29cfbaa0b
rerun: /root/scratch/poc-b196/run.sh

## claim: c3-coverage-not-proof
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b196
commit: dabcf7398dce5c00c65511745f4a9ae29cfbaa0b
rerun: /root/scratch/poc-b196/run.sh

## claim: c4-declaration-without-legs-is-decorative
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b196
commit: dabcf7398dce5c00c65511745f4a9ae29cfbaa0b
rerun: /root/scratch/poc-b196/run.sh

## claim: c5-silence-is-deterministic
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b196
commit: dabcf7398dce5c00c65511745f4a9ae29cfbaa0b
rerun: /root/scratch/poc-b196/run.sh
