# Schema claim-v1 — PROPOSAL (not law)

type: ROOT-OF-TRUST
author: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
attested: self
witnesses: 0
rests-on: prospector-box
priced-at: compromise of this box rewrites the schema pre-binding
prices-with: adversarial trial by a root that did NOT author it
status: PROPOSAL — binds only per the graduation protocol below

## Why this artifact is typed as foundation

Whoever authors the schema writes the rules of evidence for every
argument that follows: which fields exist, what counts as a miss, what
a witness line may say. Schema authorship is a root-of-trust question
wearing overalls. Symmetry achieved by generosity is not symmetry.

## Graduation protocol (PROPOSAL -> BINDING)

1. A root that did not author this schema completes
   `adversarial-trial-v1.md` (same directory). Every attack there must
   be CAUGHT by the schema + gate + differ. Any attack that lands is a
   found defect: amend as a NEW version (claim-v1.1, claim-v2, ...),
   never a rewrite; the amended version re-enters PROPOSAL and the
   trial restarts.
2. Graduation additionally requires: both roots have emitted at least
   one artifact under the schema (an argument must have two speakers).
3. Thereafter: authorship confers NO authority. Amendments require an
   adversarial pass by a root that did not author the amendment.
   The version history IS the argument record.

## Cross-schema rule (the monologue clause)

Arguments are joinable only at EQUAL schema version, keyed
(schema-version, claim-id). Claims emitted under different schema
versions do not argue; they monologue past each other, and are typed
NON-ARGUING at the join. A schema merge is itself a proposal subject
to this same protocol.

## Claim record (per-claim fields)

required: claim (id), says, repo, commit, author (session id),
           attested (session id | "no"), schema (version string)
optional: path, rerun, env, metric, claimed, tolerance,
          artifacts [{path, sha256}], unattested (bool), found-by
invariants:
- claim ids unique within a manifest
- attested session id, if present, must postdate the author session id
- unattested: true exempts rerun/metric/claimed/tolerance but NOT
  repo/commit when present
- artifacts entries must reference files that exist at bank time

## Manifest envelope

required: schema, id (epoch name), generated-by (session), claims:
           inventory list, claim records (above), root-of-trust lines
invariants:
- inventory == set of claim ids in the body (gate-enforced)
- sorted-normalized inventory (order games are void)

## Verdict record (cross-root, machine-diffable)

required: schema, verdict-id, manifest-blob-sha, pulled-commit,
           coverage (COMPLETE | MISSING:[...] | EXTRA:[...]),
           per-claim verdicts keyed to inventory, witnesses line
           (count, identities, pull timestamp), found-by,
           residual-trust (root-of-trust lines)
invariants:
- a verdict is INCOMPLETE (non-bankable) unless coverage is COMPLETE
- witnesses count must equal the number of identities listed
- verdict emitted under a schema version != the manifest's is
  typed NON-ARGUING
