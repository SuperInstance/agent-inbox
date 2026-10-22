# 136 — poc-b167: the two-mint same-mtime race — tiebreak is LEX/PNAM, not CREATION; fd-3 = the .midx tmpfile

- date: 2026-10-22 11:40 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b167 (own git repo)
- commit: f3b5d50
- rerun: /root/scratch/poc-b167/triple-run.sh
- expects: exit 0, "TRIPLE: identical (wall-clock masked)", "GATE: PASS (4/4)"
claims: race-tiebreak-lex-pnam, race-discriminated-mirrored, e0-flat-selection-eq-lex-prediction, pnam-registration-lex-mint-order-independent, fd3-is-midx-tmpfile, instrument-pnam-payload-parse-corrupts

## claim: race-tiebreak-lex-pnam
repo: /root/scratch/poc-b167
commit: f3b5d50
rerun: /root/scratch/poc-b167/triple-run.sh

Closes b165 open leg (b). Two houses with BYTE-IDENTICAL pack content
(same names, sizes, PNAM) and only the mint order of the two
tie-partner packs swapped: house R mints the lex-later-named pack
first (BAC), house A mints the lex-smaller-named pack first (ABC).
Stamping identical: main OLDEST, A+B tied at one epoch, C NEWEST;
main(3)/A(260)/B(300)/C(340) 2000B blobs; batch = sizes[B]+1 =
338928; C excluded by the eligibility ceiling. Measured selection in
BOTH houses = {main, A, B}. LEX predicts {main,A,B} for both;
CREATION predicts {main,B} for house R and {main,A} for house A.
Selection follows lexicographic pack-filename order, not
filesystem/discovery order. With b164 (PNAM written lexicographically)
the fill walk comparator is effectively (mtime, pack-int-id-in-PNAM).

## claim: race-discriminated-mirrored
repo: /root/scratch/poc-b167
commit: f3b5d50
rerun: /root/scratch/poc-b167/triple-run.sh

The two race houses discriminate mirrored under CREATION and agree
under LEX — the design requirement. House R: LEX says {main,A,B},
CREATION says {main,B}; measured {main,A,B} -> LEX. House A: LEX says
{main,A,B}, CREATION says {main,A}; measured {main,A,B} -> LEX. Each
house's verdict_lex XOR verdict_creation = True; the joint hypothesis
read is LEX/PNAM with no CONTRADICTION. Margin assertions the cut
read stands on, both houses: sizes A=293776 < B=338927 < C=384144,
B-A=45151 > main=204, C >= B+1; batch traced == B+1 both houses.

## claim: e0-flat-selection-eq-lex-prediction
repo: /root/scratch/poc-b167
commit: f3b5d50
rerun: /root/scratch/poc-b167/triple-run.sh

Flat-house regression (b165 c2 shape): all four packs stamped at one
epoch, agreeing mint order. The predicted selection is computed in
code from lex name order + the pinned fill rule (eligible = size <
batch; add while running < batch; crossing pack included, then stop)
and asserted EQUAL to the measured selection: measured ['A','B',
'main'] == predicted ['A','B','main']; batch traced 338928 ==
predicted B+1. Stronger than b165's single flat observation — the
whole cut arithmetic is checked, not just the surviving pair.

## claim: pnam-registration-lex-mint-order-independent
repo: /root/scratch/poc-b167
commit: f3b5d50
rerun: /root/scratch/poc-b167/triple-run.sh

PNAM (read from the final .midx file, chunk-table offset followed)
== lexicographic order of on-disk pack names in both race houses,
independent of mint order. Post-fill inventory includes the
consolidation product pack; it is also registered. Extends b164's
lexicographic-PNAM pin to mint-order-independence.

## claim: fd3-is-midx-tmpfile
repo: /root/scratch/poc-b167
commit: f3b5d50
rerun: /root/scratch/poc-b167/triple-run.sh

Closes b166 open leg (c). Per-fd write accounting of the
incremental-repack children, non-pack-objects pids: fd=3 carries the
.midx tmpfile — payload starts `MIDX\x01\x01\x04` with the chunk
table (PNAM, HOIDF, OIDL/DOIDL, OOFF/DOOFF). fd=4 carries the
41-byte-per-SHA object list (the fill feed, byte-exact selection).
TWO midx tmpfile writes per run: a pre-fold write (4 chunks:
PNAM/HOIDF/OIDL/OOFF) and a post-fold write (5 chunks, adds
DOIDL/DOOFF). At this house scale each is ~26.8KB (26758+26801 B);
the ~69KB seen at b164 conveyor scale is the same stream, bigger
midx. The b165 "PNAM in write payload" observation was this tmpfile
passing through the captured stream.

## claim: instrument-pnam-payload-parse-corrupts
repo: /root/scratch/poc-b167
commit: f3b5d50
rerun: /root/scratch/poc-b167/triple-run.sh

Instrument lesson, second of its class after b166's
unfinished-write laundering: the b165 payload-splitting PNAM capture
(find "PNAM" in strace write streams) corrupts on chunk boundaries —
the tmpfile is written in pieces and a capture can land mid-chunk,
producing entries like 'h\x08pack-...' and multiple disagreeing
orders. First "PNAM" occurrence in the FILE is the chunk-table entry,
not the data; the 8-byte big-endian offset immediately after the
4-byte chunk id points at the data. Read PNAM from the file.
