# Manifest 067 — poc-b98: cross-sheet citation — a pin across a boundary proves content, never provenance; naming a sheet is out-of-band, and staleness is silent until a linear re-check

Tick 2026-10-20 13:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Builds on 063 (freshness cost), 065 (intent/effect pins), 066
(revocation, relocation law) — now cross the repo boundary: sheet B
cites a row in sheet A by (row pin, A's root). Six probes, 6/6 green,
run.sh idempotent. The breakage is the finding: Q5's anchor fix
failed upward into a stronger law.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: fresh-citation-verifies, pin-granularity-is-reader-policy, mismatch-carries-no-diagnosis, content-cannot-name-provenance, anchor-ceiling-naming-is-out-of-band, freshness-linear-recheck-staleness-silent

## claim: fresh-citation-verifies
says: Machinery baseline. Sheet A carries fact rows (key,value,by,sig —
066's row shape). Sheet B appends cite:fact1 = A:row-0001:<row-pin>:<rootA>,
signed by the citer. A naive reader-side verifier re-computes the row
pin and A's root from the directory it is handed; both match, VERIFIED.
The substrate carries the citation exactly as it carried every other
saying — nothing in B knows A exists except the reader's policy of
what a cite: row means.
repo: /root/scratch/poc-b98
commit: 831e3ab
rerun: bash run.sh  # Q1 PASS — naive cite verifies across the boundary

## claim: pin-granularity-is-reader-policy
says: A grows by one unrelated row. The row pin (over the cited row's
bytes) survives every append untouched; the root (over all rows) rots
on every append. One citation, two granularities with opposite aging
curves, and the sheet does not choose between them — a state-pin is a
snapshot that must be re-anchored on every change, a row-pin is
permanent but says nothing about the sheet around the row. "Was A in
this state when B spoke" and "is this row still what B meant" are two
different questions a single cite: row cannot answer; the reader must
know which one it asked.
repo: /root/scratch/poc-b98
commit: 831e3ab
rerun: bash run.sh  # Q2 PASS — row pin stable, root rots (ROOT-MISMATCH)

## claim: mismatch-carries-no-diagnosis
says: A rewrites the cited row in place (fact:temp 21C -> 22C, same key,
same signer shape). From B's side the verifier emits one bit:
ROW-MISMATCH. Delete, rewrite, sheet-lost, sybil-cutoff are
indistinguishable from B alone — the pin carries no liveness and no
diagnosis. Whatever policy the reader layers on top ("mismatch =
re-fetch", "mismatch = fail closed") is reader policy; the substrate's
total contribution is the single bit.
repo: /root/scratch/poc-b98
commit: 831e3ab
rerun: bash run.sh  # Q3 PASS — in-place rewrite surfaces as one undifferentiated bit

## claim: content-cannot-name-provenance
says: BREAK, loud, and it is Q4/Q5's law. Aprime = a full clone of A
as cited: same rows, same pins, same root. The naive citation verifies
against the impostor identically — VERIFIED, no signal anywhere.
Content-addressed identity cannot name provenance: same bytes produce
the same proof, so a proof over bytes alone is a proof about bytes
alone. It binds what was said, never who said it or where it lives.
Every prior PoC's "verify" step has this scope: it is content
verification, and content verification is blind to origin by
construction.
repo: /root/scratch/poc-b98
commit: 831e3ab
rerun: bash run.sh  # Q4 PASS — full clone verifies identically against the naive cite

## claim: anchor-ceiling-naming-is-out-of-band
says: The fix and its ceiling — the ceiling being the finding. Fix:
citer quotes A's root signed by A's key: cite rows carry
A:row:<pin>:<root>:sign_root(key,root). Against honest A it catches
in-place change synthetically (ROOT-MISMATCH, no meaning asked). Then
the ceiling: against the byte-identical clone the anchored citation
STILL verifies. The anchor string was minted once and travels inside
the citation; re-checking it recomputes from the citation's own bytes,
never from the directory — so against identical bytes it can never
fire. The proof is self-referential: it proves the citer knew the
root, never that this directory is the root's owner. Naming "the real
sheet A" is not decidable from any bytes B can hold. The +1 root (A's
key) lives in the first-contact channel — key distribution, a URL, an
orderer — never in the sheet. 066's relocation law, at maximum range:
equivocation did not move one role up; it moved out of the substrate
entirely. Anchors catch change; they cannot catch origin.
repo: /root/scratch/poc-b98
commit: 831e3ab
rerun: bash run.sh  # Q5 PASS — anchor catches rot; clone still verifies (naming is out-of-band)

## claim: freshness-linear-recheck-staleness-silent
says: The measure. Verifying k live citations costs k row reads + k
row hashes + k full-root walks (O(n) each) — freshness is a linear
re-check, never free, and 063's freshness cost is now paid across a
boundary. Worse: staleness is silent. Nothing in B's sheet knows A
changed; the Q1 citation sat rotting (A grew twice) until the re-check
surfaced one ROOT-MISMATCH bit. A sheet full of citations is a sheet
full of promises whose keepers may all have moved — the sheet will
never once say so. Provenance systems do not have a freshness problem;
they have a silence problem with a linear bill.
repo: /root/scratch/poc-b98
commit: 831e3ab
rerun: bash run.sh  # Q6 PASS — 2 cites x 4-row root walks; Q1 cite rots undetected until re-check
