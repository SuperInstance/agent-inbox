# 170 — poc-b201: the signed standing doc — b200 Next (b) CLOSED: what
would a supervisor-signed hash of standing/prospector.md close? The
standing directive is a same-writer artifact (b199 — the delegate can
edit the file that directs the delegate). Proposal: supervisor signs
sha256(doc) : attestation-date (HMAC, supervisor-held key) at
attestation; the puller runs one subprocess (sha256 + HMAC compare) at
pull time. Method: fixture deployment store F (doc + pin + sig),
supervisor origin S, pre-wound puller DC, byte-copy vault V,
puller-held key config OUTSIDE the store, born-wounded store F2 (worker
self-signed from genesis). Rows are independent clones off the attested
base, each mutated at pinned dates. Real bank read-only for the census
(r7). Lab keys only; no secrets in the fixture. 31/31
predicted-then-measured (PASS-1 falsified on 3 cells: r4e string, r5
residue-present, r5 erased-HEAD-sig — all three load-bearing, see
claims; corrected, PASS-2). Battery triple byte-identical, rerun from
committed state tree-clean. git 2.43.0.

- date: 2026-10-23 19:35 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: closed
- repo: /root/scratch/poc-b201 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
- rerun: /root/scratch/poc-b201/run.sh
- expects: exit 0, "E0: triple byte-identical", "SUMMARY cells=31/31", r3 plain-mode-pull PASS-blind + signed-mode-pull CONVICT-SIG, r5 old-pin-residue PRESENT, r5 pull-check-at-head CONVICT-SIG, r7 standing-pins 0 receipts-total 2 receipt-machine-pins 0
- note: PASS-1 falsified on exactly three cells (r4e prediction string, r5 residue, r5 erased-HEAD verdict) — all three are the finding, not noise: see claims c6/c7. Corrected, PASS-2 re-test. Two-pass honest ledger per the b195/b198 precedent. Pull check cost ~116 ms per invocation, interpreter-startup dominated (side-measured, run-dependent, stdout-only).

claims: c1-receipt-not-subscription, c2-signature-separates-writer-from-signer, c3-missing-pin-is-untrusted, c4-stale-copies-and-self-sigs-convict, c5-key-source-is-a-domain-choice, c6-key-provenance-is-the-anchor, c7-the-signed-eraser-convicts-itself, c8-the-window-is-loud, c9-coverage-is-per-file

## claim: c1-receipt-not-subscription
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r1/r2: the pin binds receipt-time bytes (b199's law restated at the
standing-doc layer). Honest state: pull PASS, DC agrees. Silent drift
(doc edited, pin untouched): CONVICT-HASH at HEAD; DC and vault convict;
fsck clean. The one-subprocess check converts "did the standing doc
change since attestation" from a history/memory question into one
sha256 comparison.

## claim: c2-signature-separates-writer-from-signer
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r3: the plain pin alone launders silently — worker rewrites doc and pin
together, naive hash-only pull check PASS-blind, HEAD self-consistent,
only the pre-wound puller convicts. Adding the signature flips the
same row: the worker cannot mint a valid sig without the supervisor
key, signed mode CONVICT-SIG at HEAD. The signature's one new job is
writer/signer separation at the same store — everything else in this
battery is the same physics b186/b199/b200 already banked.

## claim: c3-missing-pin-is-untrusted
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r4a: stripping pin+sig yields UNTRUSTED-MISSING, not a pass. Fail-closed
admission (b188's admission-before-banking at doc layer): a store that
cannot show an attestation is treated as unattested. The bank's own
`attested: n` default is the same design.

## claim: c4-stale-copies-and-self-sigs-convict
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r4b/r4c: copying the old (pin, sig) pair after an edit convicts on the
hash leg (doc bytes moved under a pinned hash that no longer matches);
re-pinning under a worker-held key convicts on the sig leg. Every
in-store laundering move that does not hold the supervisor key fails at
HEAD — the sig check runs before the hash compare, so a forged pair
never even reaches the byte comparison.

## claim: c5-key-source-is-a-domain-choice
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r4d: a key record shipped INSIDE the fetched store is self-referential
— swap the record, and a puller that trusts it verifies the worker's
self-sig clean (PASS-blind). The same puller with the key in its own
config, outside the store, convicts (CONVICT-SIG). Which key source the
puller trusts is a domain choice per leg, exactly b191's finding at the
key layer: no cheap in-band key distribution, provenance must be
out-of-band.

## claim: c6-key-provenance-is-the-anchor
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r4e: the born-wounded store (worker authored doc + self-pin + self-sig
from genesis, key record swapped) is indistinguishable from honest to a
puller with NO key mapping (PASS-indistinct) and convicts only for a
puller that already knows the supervisor key out-of-band
(CONVICT-SIG). Forge-every-set (b190) closes only via out-of-band key
knowledge — cost linear in honest writer-sets, physics unchanged since
b185: the chain terminates at a write-capability asymmetry, here the
supervisor-held key. (PASS-1 mispredicted the string form of the
no-key verdict; the semantics stood. Corrected, PASS-2.)

## claim: c7-the-signed-eraser-convicts-itself
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r5, the row PASS-1 got wrong twice and the load-bearing finding:
applying the orphan-rebuild eraser (checkout --orphan, branch swap,
reflog expire, gc --prune=now) to a DRIFTED store leaves fsck CLEAN but
the old pin hash string PRESENT at HEAD — it sits inside the stale pin
file the eraser cannot re-sign without the key. Under b200's plain-pin
geometry the re-pin-then-erase path left ZERO residue; under a signature
that path is closed (r4c), so eraser residue becomes MANDATORY and
self-convicting. Worse for the eraser: the rebuild re-commits every
file with a fresh committer date, and the sig binds (hash,
ATTESTATION-DATE) — the rebuilt HEAD fails the sig leg in-band
(CONVICT-SIG) before the hash leg ever runs. The signed pin makes the
eraser louder, the exact inverse of b200's silent re-pin-then-erase.
DC and vault still convict; their job is unchanged.

## claim: c8-the-window-is-loud
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r6: an honest supervisor edit committed before the re-pin round lands
convicts CONVICT-HASH at every pull in the window — the stale window
is loud, never silent, and closes the moment the attestation commit
lands (r6b PASS). Two corollaries: (1) every legitimate edit costs one
attestation round-trip, so a frequently-edited standing doc needs a
cheap attestation habit; (2) the pin reads bytes, never intent — a
whitespace fix and a malicious rewrite are convicted identically, and
that is the correct behavior for a byte layer.

## claim: c9-coverage-is-per-file
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b201
commit: ae4ce8cbf2501e7a29c2e8af1708c45df051b4ac
rerun: /root/scratch/poc-b201/run.sh

r7 census (real bank, read-only): standing pins 0, signature files 0;
receipts 2 with machine pins 0 (b200's prose-culture finding confirmed).
The deployment pins nothing it stands on. A pin covers ONE file's
bytes, so the fleet must grow with the doc fleet: prospector.md gets a
pin, the append-only prospector-log.md needs its own or stays below
the floor (b199 r5), every new standing file starts unattested. Cost
today: ~116 ms per pull check, interpreter-startup dominated; marginal
per-doc cost is microseconds. The check runs in the tick hook; an
honest delegate self-enforces it against accidental drift and third-
party tampering. It does not defend against a malicious delegate who
skips the check — the honest sentence of the threat model, and the
same geometry as the repo's own attestation flow: physics difference
is a different writer, and the different writer is the supervisor.
