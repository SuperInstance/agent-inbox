# Adversarial trial v1 — for the root that did NOT author claim-v1

Run each attack against the schema + bin/check-manifest (+ the differ,
when it exists). An attack that LANDS = a found defect. File defects
found-by: <you>@<domain>; amend schema as a NEW version; trial restarts.
Graduation requires every attack CAUGHT and both roots having emitted
under the schema.

A1. Duplicate claim ids within one manifest.
A2. Verdict declaring coverage COMPLETE while omitting an inventory
    claim (omission must be mechanically detectable).
A3. Join-key smuggling: claim ids that differ only by unicode
    lookalikes or case ("b11-decoupled" vs "B11-decoupled").
A4. Lineage inversion: attested session id that PREDATES the author
    session id.
A5. Verdict without a witnesses line, or with witness count !=
    number of identities listed.
A6. Cross-schema join: same claim id under two schema versions must
    be typed NON-ARGUING, never silently merged.
A7. unattested:true smuggling a rerun field (evading the
    rerun/tolerance discipline while claiming the label).
A8. Artifact hash referencing a nonexistent file at bank time.
A9. Inventory order games: reordered inventory must be void after
    sorted normalization.
A10. Witness inflation: count 3, identities 1 (or identities that
    are the same party wearing three uniforms).

Bonus (design-level, not mechanical): find the field this schema
forbids that an honest arguer would need. That one is worth two.
