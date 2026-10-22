# 156 — poc-b187: the grammar gate's failure classes — what agent-inbox's check-manifest v2 actually verifies, attacked class-by-class: the gate checks object existence + file presence + first-line inventory parity, and is blind to placement (phantom citations), authorship, temporality, double-banking, self-applied unattested labels, prose-shadowed citations, and second conflicting claims: lines; b186's bytes-not-truth predicted every blind class — the gate is a syntax floor, the attestation layer and the archive are the semantic layers

- date: 2026-10-23 07:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b187 (subdir of scratch superrepo; fixture/ rebuilt by run.sh)
- commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
- rerun: /root/scratch/poc-b187/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "PROBE OK", battery verdicts a1-a6/f4 all SUMMARY PASS
- note: fixture clock pinned (2026-10-20 base, 2030 for the future commit); battery triple-run sha-identical (6e1e6024...); gate binary read as source, never modified; git 2.43.0.

claims: e0-geometry, c1-controls, c2-phantom, c3-author-mismatch, c4-double-bank, c5-epoch, c6-unattested-launder, c7-prose-shadow, c8-inventory-first-match, c9-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

Fixture repo R: one real work commit W1 (pinned 2026-10-20), one dangling
commit-tree object D1 (never on any ref), one reachable future commit F1
(2030-01-01, on side ref then reset away). Attack manifests minted per
fraud class; the REAL gate bin/check-manifest run per manifest; verdicts
recorded. Rerun rebuilds everything from run.sh; committed manifests
regenerate byte-identical (verified: tree clean after rerun).

## claim: c1-controls
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

Gate fails CLOSED exactly on: nonexistent hash (COMMIT MISS), missing
rerun file (RERUN FILE MISS), first-line inventory over-declaration
(INVENTORY MISMATCH). Well-formed honest claim PASSes. The fail-closed
surface is syntactic: resolve-ability, presence, first-line parity.

## claim: c2-phantom
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

A1: manifest cites dangling D1. rev-list --all count 0 (unreachable),
cat-file -t = commit. Gate: PASS. EXISTENCE != PLACEMENT: cat-file
proves the store holds the bytes, not that any history ever referenced
them. A claim can cite work that was never committed to any branch.
Closure: one subprocess (merge-base --is-ancestor, measured rc=1 on D1).

## claim: c3-author-mismatch
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

A2: manifest author: names the supervisor; cited commit authored by
probe. Gate: PASS — the parser reads repo|path|commit|rerun|unattested
only; author: is never compared. The claim's author attestation is
entirely the supervisor's separate act. Closure: one subprocess
(git log %an <%ae>) + string compare; manifest format already carries
both fields, zero schema cost.

## claim: c4-double-bank
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

A3: one commit W1 cited by two manifests (a3-first, a3-second). Both
PASS. The gate is per-file by construction; no cross-manifest index.
Same work banked twice is invisible at the grammar layer. Closure
belongs to the bank layer (a cross-manifest citation scan), not the
tool — noted as design scope, not a defect.

## claim: c5-epoch
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

A4: manifest dated 2026-10-01 cites F1 with committer date 2030-01-01 —
work performed four years after the claim was filed. Gate: PASS.
- date: is a bullet the parser never reads; committer epoch never
compared. Closure: one subprocess (%ct) + integer compare against the
date: bullet's epoch (1790784000 < 1893456000 measured).

## claim: c6-unattested-launder
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

A5: a fresh work claim self-labels unattested: yes. Gate: PASS with
"UNATTESTED (no rerun required; repo/commit checked)" — the opt-out
intended for retro/delegated claims is self-applied, laundering the
claim out of the rerun requirement. Policy/grammar boundary, not
physics; a bank policy (unattested only via supervisor annotation)
closes it without code.

## claim: c7-prose-shadow
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

A6: inside the claim body, a decorative line starting commit: <F1-hash>
(# cross-ref comment) precedes the true commit: field. The field regex
is unanchored prose-unsafe and setdefault keeps the FIRST match: the
bogus citation wins, the true field is ignored, and the gate PASSes a
manifest whose effective evidence is the never-yet-performed 2030
commit (verified by re-parsing with the gate's own regex; the trailing
comment survives into the field value and is saved only by
.split()[0] at cat-file time). Two fragilities in one: prose can
shadow fields, and field values are not validated as bare hashes.

## claim: c8-inventory-first-match
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

F4: manifest whose second claims: line contradicts the first
(claims: c4 vs trailing claims: zz-phantom). Gate reads the FIRST
line starting with claims: — the contradiction is decorative, PASS.
Inventory is first-match, not unique-match; a manifest may carry
multiple conflicting inventories and the gate vouches line one.
(The true-mismatch control c4 — first line over-declaring — IS caught.)

## claim: c9-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b187
commit: 8f64eeb7efd8514ed3f796c9fde567d4724851ad
rerun: /root/scratch/poc-b187/run.sh

Laws: existence_is_not_placement / the_gate_reads_authors_never /
the_gate_has_no_clock / the_gate_has_no_ledger (per-file scope) /
labels_launder_themselves (self-applied opt-out) / prose_is_a_field
(unanchored regex + first-match) / inventory_is_first_match.
The gate's honest equivalence class: "this object store holds bytes
with this hash, and a file with this name exists." That is a correct
and deliberate floor — every blind class is closed by a layer the
repo already has: attestation (authorship, truth), the archive
(persistence), bank policy (dedup, unattested labeling), or a one-
subprocess field check (ancestry, epoch) the manifest schema already
supports. b186's bytes-not-truth was the prediction; b187 is the
instantiation class-by-class.
