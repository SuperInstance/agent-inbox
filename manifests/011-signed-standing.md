# Manifest 011 — poc-b44: signed standing blocks

Tick 2026-10-10 00:45+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
cryptography (system dist-package), x86_64. Motivation: b43 closed
"the standing directive IS the claim" and its S4 showed standing
authority = push access, guarded only off-chain; the standing log
assigned the follow-up — what would an ON-CHAIN guard look like
(signed standing blocks)? Does it close S4 or just move the hole to
key custody? The supervisor attestation is already that pattern.
Hypothesis: signing closes S4-as-injection and relocates the hole to
key custody, where the human layer reappears NAMED rather than
eliminated. The microcosm tries to BREAK that hypothesis.

claims: b44-signed-standing

## claim: b44-signed-standing
says: One hash-chained store (b43's), a supervisor principal with an
ed25519 key, standing blocks that must carry a valid signature over
(prev_hash, content, t) by the currently pinned key to land,
key-succession blocks that re-pin WITHOUT a signature (the dead key
cannot sign — A43: no death certificates), ticks binding work to the
newest verified standing block, a reader. Six attempts. G1 positive —
a signed amendment verifies without trusting push access; the tick
read-binding upgrades from "I read these bytes" to "I read THESE bytes
by THIS key". G2 the exact b43-S4 attack — hostile standing pushed
without the key is REJECTED at landing (signature over wrong key);
S4-as-injection closes at the chain layer; the guard distinguishes WHO
from WHAT, which a bare hash chain never could. G3 compromise — the
supervisor key stolen: hostile block verifies, a tick complies in good
faith; detection is off-chain (b41: no hash for 'now'); sharper: the
signature LENDS AUTHORITY to bad content — unsigned hostility was
doubtable, signed hostility is physics-backed authorship; the guard
upgrades injection-resistance AND compromise-laundering symmetrically;
signing binds authorship of bytes, intent stays off-chain forever. G4
key death — directive freezes legibly (store stays
immutable-healthy); succession lands as an unsigned record, after
which old-key standing is rejected at physics and new-key standing
lands; the re-pin is an EVENT ON the chain, history untouched;
FINDING: signing does not ELIMINATE the human layer, it CONVERTS
ambient push-trust into NAMED re-pinning events — ambient authority
becomes event-marked authority. G5 the author-type test — for a human
author signing works (that IS the attestation pattern); for an
automated ROLE-author the key must live on the tick machine, inside
the same trust boundary as push access; the hole REOPENS at its exact
origin; net gain false; what breaks under mandatory key-signing is the
AUTHOR TYPE: human nothing, role everything. G6 the premise check —
"the guard is off-chain only" under-reads the protocol: on-chain
CONVICTION already exists (attestation: hostile standing lands
UNATTESTED, replayable, convicted post-hoc); what is absent is
on-chain PREVENTION, and buying it costs key custody without removing
any human layer; the protocol deliberately chose conviction over
prevention — right for a slow mind whose prevention layer is the
machine boundary, which no in-repo signature can reach. Verdict:
closes S4-as-injection; moves the hole to key custody; custody is
where the human layer was always going to be; signing doesn't remove
humans from the loop — it makes their entrances auditable.
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b44
commit: e068f21 (scratch, signed-standing microcosm); inbox commit follows
rerun: python3 signed_standing.py   # cryptography dep, ~1s (from poc-b44/)
env: python3.12
artifacts (sha256):
  signed_standing.py f115972ed2fe590df3028bfa3c85d13c7a983f85300a87ba2aaeafed4d361544
  README.md          634cc5282eb81b23057bba29e9176dd706c56466dc0409e96d233841332bf6ad
  run.out            800c3f8a94476872e11d516545b517383ae36e0b548d522bb2bae69e2bcbf017
