# 141 — poc-b172: the fill's split act — intent row vs completion unit (b171 Next (c) CLOSED)

- date: 2026-10-22 20:05 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b172 (scratch repo, /root/scratch)
- commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
- rerun: /root/scratch/poc-b172/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "GATE: PASS (E0=True c1=True c2=True c3=True c4a=True c4b=True c4c=True)"
claims: e0-intent-only-invocation, c1-structural-vouched-middle, c2-completion-needs-second-invocation, c3-expire-unconditional-across-no-fire, c4a-completion-not-rm-equivalent, c4b-bare-verb-reproduction, c4c-file-first-deletion-is-sticky

## claim: e0-intent-only-invocation
repo: /root/scratch
commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
rerun: /root/scratch/poc-b172/run.sh

One `maintenance run --task=incremental-repack` invocation writes
intent only. House: main pack (3 objects) + two 200-blob doses; fold
geometry per R2 (b168): selection {main, smaller-pile} (which pile
folds is zlib-noise order; asserts size-independent), product F1 with
exactly 203 objects, sources detected by member-set inclusion (exactly
2 packs). Measured after inv1: exactly one new pack, ZERO packs
removed, sources still on disk, copies 606 / unique 403 / dupes 203.
Consolidation is not achieved by the act that mints the fold product
— the dupe era is the act's own resting post-state.

## claim: c1-structural-vouched-middle
repo: /root/scratch
commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
rerun: /root/scratch/poc-b172/run.sh

The fill's middle is structural and vouched, where loose-objects'
middle (prune-packable) was an aggregate counter. At the mid-state
REST: `multi-pack-index verify` passes, and PNAM names the fold's
inputs and product side by side (as .idx names) — the pending
consolidation is NAMED, not just counted. Measured correction to the
b167-era model: on this git build the RESTING midx carries only 4
chunks (PNAM/OIDF/OIDL/OOFF); DOIDL/DOOFF duplicate-record chunks
never appear at rest — b167's 5-chunk post-fold tmpfile write is
transient, and the resting intent row is pack-name coexistence, not
an explicit dupe claim. Also measured: the midx header is 12 bytes
(magic + 2 version bytes + chunk-count + base-count + 4-byte
num-packs), not 8 as previously assumed. Corollary: `verify` vouches
the coexistence of source and product packs without flagging the 203
duplicated objects — mid-flight duplication is legal, vouched state.

## claim: c2-completion-needs-second-invocation
repo: /root/scratch
commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
rerun: /root/scratch/poc-b172/run.sh

Completion requires a second invocation (b168's "one round late"
confirmed at rest): inv2 fires NO fold (<2 candidates — F1 is the
largest/anchor, the remaining pile alone is affordable) yet expires
both source packs; copies 403 == unique, dupes 0; the midx is
rewritten to the two surviving packs (sha changes mid -> post). The
fill's completion unit (two invocations: fold write, then expire) is
longer than its grammatical unit, same shape as b171's loose-objects
two-fire sequence.

## claim: c3-expire-unconditional-across-no-fire
repo: /root/scratch
commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
rerun: /root/scratch/poc-b172/run.sh

The act's two halves are independently gated: inv2 minted ZERO packs
(the fold half did not fire — the >=2-candidate gate failed) while
still expiring both sources. The fold half fires iff >=2 candidates;
the expire half runs on EVERY invocation. Completion of a pending fold
is therefore NOT coupled to new work arriving — a repo that stops
receiving doses still completes its pending consolidations on the
next invocation (contrast the starvation-stall alternative, tested
and refuted here).

## claim: c4a-completion-not-rm-equivalent
repo: /root/scratch
commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
rerun: /root/scratch/poc-b172/run.sh

The completion boundary is NOT rm-equivalent — the exact opposite of
b171 c2's loose-objects second fire (census- AND sha-equal to a
hand-rm). Twin house: hand-rm of both source packs' files (6 files:
.pack/.idx/.rev) + out-of-grammar `multi-pack-index write`. Result:
pack file sets census-equal to the janitor-completed house, but the
midx still LISTS the removed packs (a plain write does not drop
entries whose coverage it cannot compute), `multi-pack-index verify`
FAILS ("failed to load pack in position 1/2"), and the midx sha256
differs from the janitor's. The fill's completion carries an
in-store integrity witness living in the INDEX layer, not the pack
layer: the loose-objects act's second fire left no such witness; the
fill's does.

## claim: c4b-bare-verb-reproduction
repo: /root/scratch
commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
rerun: /root/scratch/poc-b172/run.sh

Verb-level reproduction: one fill + the bare `git multi-pack-index
expire` OUTSIDE the maintenance wrapper yields a byte-identical midx
(sha256-equal to the janitor-completed house), and the verb itself
removes the source files from disk. The janitor's completion half IS
one substrate verb. So the store vouches coverage-computed
completion, never which actor invoked the verb: byte-identity
discriminates WHICH grammar produced the state (coverage-aware verb
vs file deletion) but not WHO ran it. The witness is structural, not
authorial.

## claim: c4c-file-first-deletion-is-sticky
repo: /root/scratch
commit: d7a0e5d9669dfa0e14b5d4216dac74720f1efe4c
rerun: /root/scratch/poc-b172/run.sh

Stickiness of file-first deletion: after the naive rm (c4a), running
the janitor's OWN expire verb does NOT repair the midx — coverage is
computed from loadable packs, the missing files stay listed in PNAM,
verify still fails, and the midx sha is unchanged by the repair
attempt. Order matters: expire-with-files-present rewrites the index
and deletes the covered packs; rm-then-expire leaves a bricked index
the substrate's repair verb cannot heal. File-first deletion is
sticky-detectable evidence; it survives the substrate's own repair
verb. Bank design implication: where b171 required (endpoints +
counted invocations) to attest split acts, the fill adds a third
witness class — midx verify as an integrity witness at completion
boundaries, and PNAM listing-vs-disk as a sticky tamper trace.
