# 166 — poc-b197: the pinned crash — b196's crash-witness question, ANSWERED:
is returncode another self-claimed field (b185's one-clock at grammar
layer), or does a pin+observation conjoin make it sound? b196 closed with
the bug that a stdout-only TIME leg passes two crashed runs (byte-
identical silence) and picked "legs must conjoin return codes" as the
fix direction without isolating whether that conjoin is sound. This probe
isolates it. Six fixture rows (deterministic scripts, fixed bytes, pinned
worker expectations): r1 honest-ok, r2 crash-silent (no bytes, rc 1),
r3 crash-partial (one line then rc 1), r4 crash-after-output (COMPLETE
correct output then rc 1 — sha-invisible), r5 honest-empty (legitimate
silence, rc 0), r6 empty-pinned-1 (do-nothing honestly described). Four
legs over the same pins: L0 TRUST-PIN (no run — the b185 unobserved
self-claimed-field geometry), L1 SELF-TIME (run-vs-run stdout, b196's
naive leg), L2 PIN-SHA (stdout sha256 vs pin), L3 PIN-SHA+RC (conjoin
sha AND live rc vs pin). 4 x 6 = 24 cells, all predicted-then-measured.
24/24. E0 triple byte-identical; rerun-from-committed tree-clean.

Result matrix (convictions per leg): L0=0, L1=0, L2=2 (r2, r3), L3=3
(+r4, the load-bearing cell). Run-vs-run anchors nothing — any
deterministic crash self-agrees, so self-time is blind to the whole
crash class and only convicts non-determinism. The pinned sha convicts
every output-altering crash but MATCHes r4 (output is exactly the pinned
bytes; only the exit status differs). L1 convicts NOTHING in the battery;
L0 (unobserved pin) convicts nothing — a bare trust-rc grammar field
would be b185's one-clock again. What makes rc grammar sound: the leg
conjoins the worker-supplied pin with the verifier-side observation of
the process's actual exit status — a different-writer observation, b185's
correlation law one subprocess level down. r6 survives every in-band leg
(meaning rides no in-band leg; b186 bytes-not-truth / b193 parts-kit at
grammar layer — closed by attestation and bank policy, not legs). Cost:
rc conjoin is free (same single run, one integer compare); grammar cost
is one field beside expect-sha256.

- date: 2026-10-23 13:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b197 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: 6123e1ddca0525183fba2ab0b451a1c50e364993
- rerun: /root/scratch/poc-b197/run.sh
- expects: exit 0, "E0: triple byte-identical", "GATE: 24/24", convictions line "L0=0 L1=0 L2=2 L3=3", r4 x L2 = MATCH while r4 x L3 = MISMATCH (the load-bearing cell), r2/r3 x L2 = MISMATCH, all r6 cells = MATCH
- note: answers b196 next (b). Push to github still blocked (https credential absent since 2026-10-21 03:15; human must restore). Design delta for gate-v3 grammar: expect-rc: field is sound ONLY when the leg conjoins it with the live observation; a trust-only field reproduces b185.

claims: c1-silence-is-deterministic-only-against-itself, c2-the-pin-breaks-silence, c3-sha-is-blind-to-the-post-output-crash, c4-rc-is-load-bearing-exactly-there, c5-the-pin-is-claimed-the-observation-is-physics, c6-meaning-rides-no-in-band-leg

## claim: c1-silence-is-deterministic-only-against-itself
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b197
commit: 6123e1ddca0525183fba2ab0b451a1c50e364993
rerun: /root/scratch/poc-b197/run.sh

## claim: c2-the-pin-breaks-silence
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b197
commit: 6123e1ddca0525183fba2ab0b451a1c50e364993
rerun: /root/scratch/poc-b197/run.sh

## claim: c3-sha-is-blind-to-the-post-output-crash
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b197
commit: 6123e1ddca0525183fba2ab0b451a1c50e364993
rerun: /root/scratch/poc-b197/run.sh

## claim: c4-rc-is-load-bearing-exactly-there
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b197
commit: 6123e1ddca0525183fba2ab0b451a1c50e364993
rerun: /root/scratch/poc-b197/run.sh

## claim: c5-the-pin-is-claimed-the-observation-is-physics
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b197
commit: 6123e1ddca0525183fba2ab0b451a1c50e364993
rerun: /root/scratch/poc-b197/run.sh

## claim: c6-meaning-rides-no-in-band-leg
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b197
commit: 6123e1ddca0525183fba2ab0b451a1c50e364993
rerun: /root/scratch/poc-b197/run.sh
