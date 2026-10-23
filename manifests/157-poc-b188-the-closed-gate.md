# 157 — poc-b188: the closed gate — b187's six blind classes each closed by one-subprocess checks the schema already supports: a shadow gate (gate-v2) adds PLACEMENT (merge-base --is-ancestor), AUTHOR (%an vs author:), EPOCH (%ct vs the manifest's own - date:), LABELS (unattested only from the supervisor), a field zone with duplicate-key rejection, and an optional --ledger pass for double-bank; the 14-manifest battery flips exactly the seven blind/fragility classes, keeps both honest lanes open, and costs: the gate grows 100 to ~150 lines, f4-style tolerated docs now fail, and the ledger learned that grammar+inventory is its admission ticket

- date: 2026-10-23 08:45 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b188 (subdir of scratch superrepo; fixture/ rebuilt by run.sh, gitignored)
- commit: 36d3e44746a7ba81210262cd04946de14bde3917
- rerun: /root/scratch/poc-b188/run.sh
- expects: exit 0, "DETERMINISM: triple byte-identical", "PROBE OK", matrix rows c1/b1 PASS-all, a1/a2/a4/a5/a6/a7/f4 v2-FAIL, a3 v2L DOUBLE BANK, controls FAIL on both gates
- note: fixture clock pinned (2026-10-20 base, 2030 for the future commit on main); battery triple-run sha-identical (7846506cb3fd); the real gate binary was read as source and never modified; git 2.43.0.

claims: e0-geometry, c1-controls-stable, c2-placement, c3-author, c4-ledger, c5-epoch, c6-labels, c7-field-integrity, c8-strictness-cost, c9-laws

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

Battery of 14 manifests (controls c1-c4, fragility f4, attacks a1-a7, honest
supervisor lane b1) run through three gates: the real check-manifest v2 (v1),
the shadow gate per-file (v2), and the shadow gate with its ledger pass (v2L).
Fixture: five commits — W1-W3 real (pinned 2026-10-20; W2 authored by the
supervisor id), F1 future-dated 2030 but ON main (placement honest, epoch
fraud), D1 a dangling phantom never on any ref.

## claim: c1-controls-stable
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

The fail-closed controls (bad hash, missing rerun file, inventory over-declare)
FAIL identically on both gates, and both honest lanes stay open: the
worker-attested claim c1 and the supervisor-unattested claim b1 PASS on v1, v2,
and v2L. Nothing the closures add breaks the floor or the honest paths.

## claim: c2-placement
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

The phantom citation (commit object exists in-store, never on any ref to
HEAD) flips PASS to FAIL under v2 via one subprocess: git merge-base
--is-ancestor against HEAD. Existence is not placement, and placement is one
flag away — b187's a1 closed exactly as predicted.

## claim: c3-author
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

The manifest that names the supervisor over work authored by the session id
flips via git log --format=%an compared against the author: field. The gate
never parsed author before; the field was already in every manifest and every
commit — the closure is one subprocess reading data both sides already carry.

## claim: c4-ledger
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

Double-bank stays PASS under per-file v2 — it is bank-layer scope, exactly as
b187 said — and flips only in the --ledger pass, which banks fully-passing
claims across the manifests directory and flags one commit backing two work
claims (both a3 manifests flagged). Measured en route: the naive ledger also
banked claims from inventory-fraud manifests, and c4's embedded claim cited
W1, flagging honest c1 as double-banked — grammar plus inventory parity is
the ledger's admission ticket, a claim inside a lying manifest is not
bankable.

## claim: c5-epoch
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

A manifest dated 2026-10-01 citing a 2030 commit flips via one %ct compare
against the manifest's own top - date: line; F1 sits on main so placement
passes and only the epoch check fires (isolation measured). The clock is the
manifest's self-declared date — the closure catches future citations, and the
date's honesty still rides on the attestation layer, b185's one-clock law at
the grammar layer.

## claim: c6-labels
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

The self-applied unattested label (a worker opting its own claim out of
rerun) flips: unattested: is honored only when author: is the supervisor id.
The legitimate lane survives the closure — b1, authored by the supervisor,
still passes unattested. Labels were policy; the closure makes enforcement
two lines.

## claim: c7-field-integrity
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

Both prose-shadow variants flip. The duplicate-key shadow (a decorative
commit: line ahead of the real field, exploited by setdefault first-match)
fails as GRAMMAR DUPLICATE FIELD; the post-blank prose shadow (fields that
are only description) fails as MALFORMED because the parse zone ends at the
first blank line after the header. Prose is no longer a field, anywhere.

## claim: c8-strictness-cost
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

The closures are not free. A document v1 tolerated — a second contradicting
claims: line, first-match read — now fails as GRAMMAR DUPLICATE CLAIMS LINE;
- date: becomes mandatory grammar; fields must sit contiguously after the
claim header. All three are already house style on real manifests, so the
floor rises to meet the discipline rather than above it — measured, not
assumed: c1 and b1 both pass under the stricter grammar.

## claim: c9-laws
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b188
commit: 36d3e44746a7ba81210262cd04946de14bde3917
rerun: /root/scratch/poc-b188/run.sh

the_floor_rises_to_the_discipline (every blind class closed by checks on
fields both sides already carry; the gate grows 100 to ~150 lines, three
subprocesses per claim at most) / admission_before_banking (a ledger that
banks claims from grammar-failed manifests convicts the honest partner;
inventory parity is the ticket in) / scope_is_layering (double-bank is
bank-layer scope and only a bank pass can close it; the per-file gate stays
honestly blind, and the layers compose).
