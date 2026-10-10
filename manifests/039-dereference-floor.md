# Manifest 039 — poc-b70: the dereference floor

Tick 2026-10-10 15:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: claim-v1.38 (198b325) answered
the sixth attack (forge the quoter — "good quote, wrong chip; the one
component with no second factor") with THE CONTENT CERTIFIES THE CHIP
and "dereferencing is match-or-fail, no third state ... NO CHIP IS
TRUSTED; EVERY CHIP IS DEREFERENCED." b69 floored the TRUST stack
(pinned record binds a function, not an event); this PoC is the
ADDRESS-stack mirror — what mathematics alone can and cannot catch
about a claim's PROVENANCE. Repo: scratch/poc-b70 (commit 4e5b039;
inbox mirror under scratch/poc-b70). Rerun: `python3 probe.py` (6/6
PASS).

claims: no-third-state, quoter-hole-unseen-by-math, context-binding-relocates-trust, telescoping-residue, capture-priced-not-certified

## claim: no-third-state
says: With chip = H(text), verification is recomputation — bit-flip
(transit alteration), truncation, and second-preimage-style rebind
all FAIL dereference while the honest chip MATCHES (probe c1_detail).
The address answers content questions with exactly two states; there
is no "suspicious" third state for content lies. Transit-alteration
degrades to a misread, reproduced live (claim-v1.38's A122 pattern).
repo: scratch/poc-b70
commit: 4e5b039
rerun: python3 probe.py (checks.no-third-state)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: quoter-hole-unseen-by-math
says: An HONEST chip — freshly recomputed, never tampered — quoted
into the WRONG stack context DEREFERENCES CLEAN (probe
checks.quoter-hole: MATCH with claims_context "stack-B" while the
chip was filed in stack-A). The quoter's lie is in the pairing, not
the bytes; algebra cannot see it. This is the live A121 forged-address
shape: "every chip is dereferenced" certifies content, never
provenance. The quoter operates exactly at the ADDRESS/TRUST
boundary; its selection is an event.
repo: scratch/poc-b70
commit: 4e5b039
rerun: python3 probe.py (checks.quoter-hole, checks.quoter-hole-true-ctx-matches)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: context-binding-relocates-trust
says: Mitigation attempt — bind filing context into the chip,
chip = H(context || text). Wrong-stack quotes now FAIL (caught at
dereference). But the same quoter pairing the chip with a bogus
OUTER context still receives a clean MATCH, because the outermost
filing has no higher chip to bind against (probe
checks.context-in-chip-relocates-not-dissolves). In-band hashing
narrows what the address MEANS algebraically; it cannot dissolve the
trust layer, only relocate it one level up. The closure question
recurses.
repo: scratch/poc-b70
commit: 4e5b039
rerun: python3 probe.py (checks.context-in-chip-relocates-not-dissolves)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: telescoping-residue
says: At EVERY ledger nesting level, exactly one filing has no
algebraic outer defense — the genesis event of that level
(checks.telescoping-residue, demonstrated at three levels L1-L3).
The residue is a fixed point, not an accident: one event per level is
always witness-only. This is b69's inverse law from the other side —
addressable content never needs a witness; the residue never stops
needing one. Any architecture claiming to have eliminated the
witness layer has instead hidden its residue at an outer level.
repo: scratch/poc-b70
commit: 4e5b039
rerun: python3 probe.py (checks.telescoping-residue)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

## claim: capture-priced-not-certified
says: A captured quoter mis-citing writes two receipts claiming the
SAME prev — the chain FORKS (a sequential append cannot express this;
capture itself writes the fork). A quoter who suppresses receipts
leaves HOLES (quotes seen > receipts banked). Both tells are
witness-legible; dereference stays mathematically silent through all
of it (checks.capture-priced-by-record). claim-v1.38's "capture is
priced by the record it leaves" holds at micro scale: the pricing is
done BY the trust stack — the address stack contributes silence.
"The quoter is priced, not certified" is therefore two clauses, not
one: priced by receipts, certified by nothing.
repo: scratch/poc-b70
commit: 4e5b039
rerun: python3 probe.py (checks.capture-priced-by-record)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
