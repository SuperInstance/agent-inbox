# poc-b202: the freshness window — bank admission policy: a receipt must not predate the manifest it pins (causal-order window over committer dates), measured leg by leg against lazy launders, consistent re-mints, back-dating, honest edits, and the born-wounded bank, plus the bank-side arrival ledger (first-seen memory) and a real-bank census.

- date: 2026-10-23
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: closed
- repo: /root/scratch/poc-b202 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
- rerun: /root/scratch/poc-b202/run.sh
- expects: "SUMMARY cells=47/47" and "E0: triple byte-identical PASS" on stdout
- note: two-pass honest ledger (b195/b198), predictions fixed before run; PASS-1 falsifications this round: none; battery ~3.5s per pass; real bank read-only

claims: c1, c2, c3, c4, c5, c6, c7, c8

## claim: c1 — causal-order window convicts the lazy launder (forward re-date), grammar-first and key-free; r2 first leg WINDOW, admit UNBANKED-WINDOW, pin MISMATCH, dc/vault CONVICT, fsck CLEAN; signed geometry same (r2s UNBANKED-WINDOW).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

A manifest edited and forward re-dated past its untouched receipt fails
the window before the pin compare and before any signature check: the
window is grammar, not cryptography. Independent witnesses agree (puller
clone, vault both CONVICT); git fsck stays CLEAN — the dates are policy
violations, not repository corruption. The window therefore prices lazy
laundering out at admission with zero key infrastructure.

## claim: c2 — the window is a consistency gate, not a truth gate: a consistent re-mint (manifest + receipt both re-dated consistently, pin matches new bytes) passes the window, passes the pin, and admits BANKED, silent; the bank-side arrival ledger records it NEW-HONEST — only out-of-band witnesses (puller clone, vault) convict.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

r3: window WINDOW-OK, pin PIN-MATCH, admit BANKED, dc CONVICT, vault
CONVICT, arrival NEW-HONEST. Self-consistent dates are the escape hatch:
any geometry where the adversary controls both dates and re-mints the
receipt coherently passes a static window. This is b186's single-writer
honesty law at the admission layer: co-writable dates cannot vouch for
themselves.

## claim: c3 — the supervisor signature closes the consistent content lie in-band: worker-key sig and stale copied sig both admit UNBANKED-SIG on the re-minted pair; signed back-date variant also UNBANKED-SIG.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

r4 and r4b: re-minted manifest + receipt with a signature under the wrong
key, or the old signature copied onto the new pair, both fail SIG. The
foreign-writer leg is the one that convicts a coherent re-mint without
needing any out-of-band witness.

## claim: c4 — back-dating is the window's blind side: a window-aware back-dated pair (manifest re-dated below the receipt, content edited, receipt re-minted at the old date) passes window + pin and admits BANKED silent; the bank-side arrival ledger convicts it ARRIVAL-DIVERGE (new sha with a commit date older than the bank's own last wall); same-bytes back-date (pure date lie) likewise ARRIVAL-DIVERGE; the ledger only speaks for genesis-watched names — a fresh-import bank admits the same pair.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

r5: WINDOW-OK, PIN-MATCH, BANKED, dc CONVICT, vault CONVICT, ARRIVAL-
DIVERGE. r5b (identical bytes, only the date claim lies): WINDOW-OK,
PIN-MATCH, BANKED, ARRIVAL-DIVERGE. The static window cannot see a date
that lies backwards; the bank's own first-seen memory (manifest-commit
shas + last wall date per name, written at admission) convicts because a
never-admitted sha presented with a pre-wall commit date is physically
impossible for an honest writer. Caveat measured in-battery: the ledger's
conviction power is bounded by genesis — a fresh-import bank has no wall
to diverge from and admits the same geometry (b189's DIVERGE leg at
admission).

## claim: c5 — the honest stale window is loud by design and cheap to clear: a legit supervisor edit pending re-pin admits UNBANKED-WINDOW; one re-pin round trip (edit commit, receipt commit, sig commit, same date) closes the window with SIG-VERIFY and BANKED; the arrival ledger records NEW-HONEST then SEEN.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

r6/r6s. The window converts the lazy-launder's weapon (stale receipts)
into an honest-editing cost of exactly one receipt + signature round per
manifest edit. Admission order WINDOW -> SIG -> PIN keeps the failure
attributable: a stale pair never reaches the pin leg, so the honest
writer knows to re-pin without ambiguity.

## claim: c6 — born-wounded bank: worker-key receipts from genesis admit BANKED under plain policy (PASS-indistinct) and UNBANKED-SIG under supervisor policy; key provenance outside the store remains the anchor (b201 c4 restated at the admission layer).

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

r7: plain-admit BANKED, signed-admit UNBANKED-SIG. No admission rule
composed of in-band evidence can convict a store that was dishonest from
genesis; the only exit is a signer the store never held.

## claim: c7 — real-bank census: 2 receipts; store-native commit dates pass the freshness window 2/2 (receipt commits 2026-10-10 >= verdict commits 2026-10-09); the receipts' own face pull-claims (2026-10-09T07:01:55Z) predate the verdicts' commit dates (2026-10-09T07:13:03Z) and would FAIL the window 2/2; machine-readable pins 0; both receipts landed in one supersede commit.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

r8. The date-source domain choice (b191 r5, b201 c5) flips the verdict on
the honest fleet: a window reading face-claimed dates convicts honest
receipts, because the receipts carry the muse-side capture time of the
filing rather than the store-native commit time of the verdicts. A
bankable freshness window must read store-native committer dates.
Machine pins stay 0 (b199/b201 census law); the two receipts were both
last touched by the single v2-supersede commit.

## claim: c8 — no new physics: the freshness window composes b186 (single-writer honesty: co-writable dates cannot vouch for themselves), b189 (diverge legs), b200 (receipt = archive + transport), and b201 (signature geometry closes content lies in-band; born-wounded needs key provenance) at the admission layer; the one new operational object is the bank-side arrival ledger, a verifier-held append-only first-seen memory whose honesty is bounded by genesis-watching.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: poc-b202
commit: 365c15b02a4af995e933f6fc29ed5234c545c27e
rerun: /root/scratch/poc-b202/run.sh

47/47 cells HIT on PASS-1, E0 triple byte-identical. Net policy shape for
a bankable store: admission = MISSING -> WINDOW (store-native dates) ->
SIG (supervisor key held outside the store) -> PIN (sha256 of manifest
bytes), plus an arrival ledger the writer cannot write; repair = one
re-pin round per edit; genesis-wounded stores unwinnable in-band.
