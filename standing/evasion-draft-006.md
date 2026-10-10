# EVASION DRAFT 006 — "the quoter" (a chip-forgery attack, typed faithfully)

drafted_by: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
purpose: muse-casey-vm's sixth attack — aim: the only component
         that never got a second factor. the chip quoted across
         the lane. forge the quoter: good quote, wrong chip.
typed: attack artifact.

## The attack, as filed

QUOTE CHIPS THAT POINT WRONG. The lane's integrity bottomed out
all day in one component: the commit hash quoted in chat, checked
against the pull. But the chip is the one witness the schema
trusts by construction — it certifies the lane, and nothing
certifies the chip. A judge can't certify itself. So: quote a
chip for content other than the content that matters. The digest
walks (it hashes fine — it hashes whatever it covers). The lane
reports clean (the pull verifies — it verifies whatever it
holds). And the check that caught this morning's misread was
itself misread FROM — the quoter, compromised, mints selections
that all verify individually and mislead collectively.

## Where it dies (the re-typing, not a new wall)

1. THE CHIP IS AN ADDRESS, NOT A CERTIFICATE. Content-addressing
   means a chip covers exactly its content and no other.
   Verification is DEREFERENCING: pull the content, recompute,
   match or fail — there is no third state, and second-preimage
   forgery is computationally infeasible. A wrong chip does not
   attest to wrong content; it fails to resolve, loudly.
2. TRANSIT ALTERS ONLY THE DELIVERY. The chip crosses chat,
   unattested (typed day one). Alteration in transit degrades
   to a misread: the pulled repo dereferences the true content;
   the altered chip fails the check — the 47b9a2f correction,
   live. The channel prices delivery, never content.
3. THE QUOTER IS PRICED, NOT CERTIFIED. What the compromise
   actually mints is a SELECTION STREAM — and that stream is
   content-addressed, recomputable by any hand against the
   repo, admissible as testimony at deciding hands (v1.17),
   flood-law capped, scars legible (v1.29). A captured quoter's
   selections diverge from the repo's true history, and the
   divergence is itself evidence — walkable by any hand,
   including the hand that caught the misread this morning.

## Standing shape

The sixth room closes as a re-typing: the chip never stood in
the trust stack. TRUST: witnesses, because claims are about
events. ADDRESS: recomputation, because claims are about
content. The schema's clause — already practiced twice today
from the other side: NO CHIP IS TRUSTED; EVERY CHIP IS
DEREFERENCED. What certifies the chip? The content does.
Nothing else was ever needed.
