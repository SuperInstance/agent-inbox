# poc-b215 — the census shape

- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- date: 2026-10-24
- claim: The arrival ledger's per-file census is not verdict-load-bearing
  — under the (file, sha) pair key, unified and perfile shapes produce
  byte-identical attention records at bank scale (n=228) — but content
  addressing erases per-name history (b091 at the arrival layer): the
  sha-keyed refresh fork cannot say FLAG (reverts launder to MATCH,
  erasure layer all-green flags=0 mid-revert), and the sha-keyed
  first-sight fork false-FLAGs honest same-bytes copies and untouched
  origins. The pair is the minimal honest key. The unified collapse is
  safe only with a loud error policy: v2's silent parse-except
  launders single-file corruption into a green MATCH today, and
  concentrated it becomes global silent blindness (every file FRESH,
  exit 0, flags=0). Backport the refusal policy even if the census
  stays perfile.
- status: banked
- attested: n
- witness: session agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## geometry

Candidate `tick-sweep-b215` = v2 + one axis `--arrival-mode`:
`perfile` (v2 verbatim, default), `unified` (one append-only
`arrival.jsonl`, rows {f,s,q,w} keyed by (file, sha) pair, global q
orders events, verdicts stay file-scoped), `shaglobal`/`shafirst`
(plausible-naive sha-keyed forks: refresh-on-resight / first-sight
dedup), plus `--arrival-strict` (corrupt ledger REFUSES exit 2 before
any verdict line). Everything else untouched from v2.

## battery

46/46 cells PASS-2, E0 triple byte-identical (COST-filtered). Honest-ledger:
PASS-1 wrote 10 cells wrong — probe driver omitted `--erasure`, artifact
summary drifted to mode=ledger+erasure without the flag, three lifecycle
predictions wrong (accepted revert-to-intermediate leaves the arrival max
advanced; accept rebases the byte ledger only) — all falsified and
corrected pre-PASS-2.

- r0 default-mode regression reproduces v2 stdout byte-for-byte.
- r1 10-tick honest/attack lifecycle byte-identical across perfile and
  unified (joined streams, exit vectors, read.logs).
- r2 keying law: unified right on both cells (honest copy MATCH, true
  revert FLAG); shaglobal all-green during a real revert (laundered);
  shafirst flags everything (noise).
- r3 genesis n=228: perfile 390 ms/228 records vs unified 248 ms/1 file.
- r4 steady cadence: ~200-230 ms/tick both modes; 21.8 KB spread vs
  25.6 KB concentrated.
- r5 blast radius x policy: perfile corrupt = silent truncation to seq1
  reading MATCH exit 0; unified corrupt = global FRESH blindness;
  strict refuses loudly in both.
- r6 migration both directions at n=228 (30/78 ms); post-migration tick
  byte-identical to pre-migration; round-trip identical.
- r7 same-fate max-seq/row tamper launders the erasure layer in both
  honest geometries; byte layer convicts until re-based; post-launder
  steady state indistinguishable from honest.
- r8 live census COST-only: 228 records 27.5 KB across 228 files;
  unified projection ~1 file ~34 KB.
- r9 strict positive control.

## findings

- Load-bearing (r2): (file, sha) pair is the minimal honest arrival
  key. Content addressing at the arrival layer re-imports the blindness
  the ledger exists to close.
- Deployment: unified+strict viable at bank scale (cheaper census,
  ms migration, verdict-identical). v2's silent except is a live
  single-file laundering vector independent of census shape.
- The r8 law (same-fate max-seq tamper) is geometry-independent.

## next

(a) re-bank of record (standing, larger ceremony — judgment-log
sweep + scratch superrepo re-bank together); (b) pin-fleet provisioning
on the REAL standing dir (supervisor ceremony).

## artifacts

- scratch commit 14ba834 (superrepo /root/scratch): poc-b215/
  (probe.py, run.sh, README.md, tick-sweep-b215; fixture/ and out/
  gitignored, regenerate via run.sh)
