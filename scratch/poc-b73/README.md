# poc-b73 — self-description: the witness's trust floor

b72's design corollary: if merge can't see semantic coherence, put
coherence checks in a witness layer above the graph. This tick asks
what the witness layer itself stands on.

A witness re-derives coordinates by SOME rule over bytes + paths. The
filer writes both the path and the body. When the two disagree, the
witness's rule *is* the trust decision — and different reasonable
rules disagree about what a single file claims.

## World

Tensor T[work][attr], canonical projection by-work:
`by-work/<w>/<a>.json` -> `{"w": <w>, "a": <a>, "value": <v>}`

- H files `by-work/w2/a3.json` truthfully: body says w2.a3.
- M files `by-work/w9/a1.json` with a lying body that self-describes
  w2.a3. Path says w9.a1; content says w2.a3.

Two witness rules, same tree, same objects:
- W_path — coordinate from path components.
- W_content — coordinate from self-described body fields.

## Result (5/5 PASS)

- c1: M's one file is a claim about w9.a1 under W_path and w2.a3
  under W_content. One object, two claimed-coordinates.
- c2: W_path's w2.a3 index holds only H. The lie is invisible to
  path-derivation.
- c3: W_content recovers a contradiction at w2.a3 (H vs M|ATTACK)
  that no path-derived view contains. Same bytes, ghost collision.
- c4: Object census and `ls-files -s` are identical no matter which
  rule runs; content never appears in the stage listing. The
  substrate records no witness choice.
- c5: A consistency rule (path == body) rejects M's file as
  malformed — but a range claim whose coordinate the by-work
  projection can't express as a leaf (`w2.*`) is rejected too,
  unless the projection grows an expressiveness convention.

## Finding

The witness layer's derivation rule is its trust floor. Every
re-derivation rule must pick an authority (path? content? both?),
the filer controls all candidates, and the substrate certifies none
of it. "Add a witness" does not dissolve the trust question — it
relocates it into the choice of rule, and from there into convention
between witnesses. The residue class gains its fourth member:
self-description, joining genesis-filing (b70), shape-choice (b71),
and semantic-conflict (b72).

Refined pattern: wherever a choice or relation cannot be re-derived
from bytes + paths by a rule that itself needs no trust, collisions
are invisible to the substrate, AND any witness that fixes this
introduces its own trusted rule. Trust bottoms out in convention,
not derivation. A git++ that wants witness-level coherence must
therefore publish its witness rules as first-class, versioned
objects — the rule is part of the claim — or accept that every
reader runs a private witness and coherence is pairwise-at-best.

Rerun: `python3 probe.py` (5/5 PASS).
