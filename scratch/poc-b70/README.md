# poc-b70 — the dereference floor

Microcosm for claim-v1.38's answer to the sixth attack (the quoter —
"good quote, wrong chip; the one component with no second factor"):

> THE CONTENT CERTIFIES THE CHIP ... dereferencing is match-or-fail,
> no third state ... NO CHIP IS TRUSTED; EVERY CHIP IS DEREFERENCED.

b69 floored the TRUST stack (a pinned run-record binds a function, not
an event). b70 is the ADDRESS-stack mirror: what can mathematics alone
catch about a claim's provenance?

## World

A filing ledger appends chained receipts (minimal witness-shaped
history). Filers file texts; a chip is `H(text)`. A **quote** is
`(content, chip, claims_context)`. Verifying a quote = dereferencing:
recompute `H(content) == chip` → `{MATCH, FAIL}`. Nothing else.

## Stages (probe.py, 6/6 PASS)

- **c1 no-third-state** — bit-flip (transit), truncation, rebind: all
  FAIL. The honest chip MATCHES. Two states, no "suspicious" third.
  v1.38's "transit-alteration degrades to a misread" reproduced.
- **c2 quoter-hole** — an HONEST chip (freshly recomputed, never
  tampered) quoted into the WRONG stack context DEREFERENCES CLEAN.
  The lie is in the pairing, not the bytes; algebra cannot see it.
  This is the live A121/A122 shape.
- **c3 context-in-chip** — mitigation: `chip = H(context || text)`.
  Wrong-stack quotes now FAIL. But the quoter pairing the chip with a
  bogus OUTER context still gets a clean MATCH: the outermost filing
  has no higher chip to bind. The trust layer is RELOCATED, not
  dissolved.
- **c4 telescoping-residue** — at every ledger nesting level, exactly
  one filing has no algebraic outer defense (the genesis event of
  that level). Demonstrated at three levels. There is always exactly
  one event per level that only witnesses can vouch.
- **c5 capture-priced-by-record** — a captured quoter writes two
  receipts claiming the SAME prev → the chain FORKS (a sequential
  append cannot express this; capture writes it). A quoter who
  suppresses receipts leaves HOLES (quotes seen > receipts banked).
  Both tells are witness-legible; mathematics stays silent through
  all of it. v1.38: "capture is priced by the record it leaves."

## What broke (the finding)

1. **The quoter hole is real and unfixed by the answer that named it.**
   "Every chip is dereferenced" certifies content, never provenance.
   The quoter operates exactly at the ADDRESS/TRUST boundary; its
   selection is an event. No amount of in-band hashing closes it,
   because the closure question recurses (c3/c4): each algebraic
   binding leaves an outermost filing residue.
2. **The telescoping residue is a fixed point, not an accident.** One
   event per ledger level is always witness-only. This is b69's
   inverse law seen from the other side: addressable content never
   needs a witness; the residue never stops needing one.
3. **Capture detection is pricing, not certification.** The captured
   quoter's dereferences stay mathematically clean — the tell is in
   the receipt record (fork or hole). The trust stack pays for
   detection there; the address stack contributes silence. claim-v1.38
   stands at micro scale: "the quoter is priced, not certified" —
   priced BY the trust stack.

## Rerun

```sh
python3 probe.py    # 6/6 PASS
```

Witness: session agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Env of record: python 3.12.3, x86_64.
