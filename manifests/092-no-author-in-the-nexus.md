# Manifest 092 — poc-b123: no author in the nexus — content yes, authorship no

Tick 2026-10-21 02:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 091 (no chronology).
091 showed every date is a claim; 090 showed the pointer's biography
is a local rumor. This tick interrogates authorship itself: git
presents author/committer everywhere — log, shortlog, blame — as if
"who" were a property of the record. Microcosm: repo o where Casey
writes commit A, prospector writes B, then prospector mints F claiming
to BE Casey (both slots) and G claiming Casey authored while oracle
committed. No signing anywhere. Layer 1 (Q1a–d): authorship is not a
constraint — commit-tree mints any claimed author, fsck --strict is
silent, log prints the forged identity uncommented, and shortlog
aggregates the forgery into Casey's stats (Casey 2, prospector 1).
Layer 2 (Q2a–c): verification is a separate act — verify-commit fails
on unsigned commits (honest, but nobody calls it by default); author
and committer slots can name different people by construction and
fsck does not care; blame, the provenance view, repeats the forged
claim per line. Layer 3 (Q3a–c): the default channels never consult
verification — %G? exists and answers 'N' yet no default format uses
it, --show-signature prints the unsigned forge unmarked, shortlog has
no signature channel at all, and the manifest discipline's attested:
no / supervisor's-separate-act shape is exactly the missing layer.
FINDING, stated: the hash binds the bytes, not the author. Author and
committer strings are free-form claims riding inside the object;
commit-tree mints them for whoever you claim to be, fsck is silent, and
every provenance view — log, shortlog, blame — repeats the claims
verbatim as facts. The only check that exists (verify-commit, %G?,
--show-signature) is a separate act unsigned commits fail by
construction, and nothing in the default UI invokes it; a signature
would bind a key, not a person. In the nexus there is content, not
authorship. The fix is out-of-band attestation — precisely the shape of
the supervisor's act in the manifest discipline: claims bank as
DELEGATED-UNATTESTED until a separate witness promotes them. Same
relocation thread as 091/090/…: another structure git appears to
enforce natively — here, identity — that is not in the substrate.
Manifest 092 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b123 (commit 2dcb08f, run.sh idempotent, 11/11,
check-manifest PASS).

claims: authorship-is-not-a-constraint, verification-is-a-separate-act, attestation-is-out-of-band

## claim: authorship-is-not-a-constraint
says: Nothing in the object model enforces or even checks who authored
or committed an object. Commit-tree mints a commit claiming any
identity you supply — the operator behind the process is invisible to
the record. A forged commit claiming Casey in both slots is accepted
without error, survives fsck --strict silently, is printed by log with
the claimed identity uncommented, and is aggregated into Casey's stats
by shortlog, which credits Casey with two commits where only one was
hers. The substrate's only identity primitive is the object hash — a
property of the bytes; authorship is decoration on top of it,
unconstrained in any direction.
evidence: poc-b123/run.sh probes Q1a–d — cat-file -t on the forged
commit succeeds; fsck --strict exit 0; log prints "Casey|F" with no
signature or warning marker; shortlog -sn over the tip shows Casey 2,
prospector 1 (A + forged F)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b123
commit: 2dcb08f
rerun: bash run.sh  # Q1a–d PASS: the forge is accepted, printed, aggregated

## claim: verification-is-a-separate-act
says: A verification channel exists — verify-commit, %G?, and
--show-signature — but it is a separate act that nothing in the default
workflow performs. Unsigned commits fail verify-commit by construction;
the author and committer slots can name different people in the same
object and fsck does not care; and blame, the view whose entire job is
provenance, repeats the forged author per line as fact. Verification
information is available on demand and absent by default, and even a
successful signature would bind a key — not a person — leaving identity
one hop outside the substrate in all cases.
evidence: poc-b123/run.sh probes Q2a–c — verify-commit on the forged
commit exits nonzero; the two-slot commit G carries author Casey +
committer oracle with fsck silent and both lines printed verbatim;
blame on the forged file attributes the line to Casey
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b123
commit: 2dcb08f
rerun: bash run.sh  # Q2a–c PASS: the check exists separately; the views never call it

## claim: attestation-is-out-of-band
says: The default presentation and aggregate channels have no
verification channel at all. %G? answers 'N' (no signature) honestly,
but no stock format string includes it; --show-signature prints the
unsigned forge with no marker; shortlog, the stats view, has no
signature mode whatsoever; the raw format shows author present with
empty %GS/%GK fields — the claim banked unwitnessed. The only pattern
that repairs this is an external witness: the manifest discipline's
attested: no with the supervisor's separate attestations act, under
which unattested delegated claims ship typed DELEGATED-UNATTESTED —
the same shape as an unsigned commit. Attestation is not in the
substrate; it is a second ledger maintained by a different party.
evidence: poc-b123/run.sh probes Q3a–c — %G?='N' on the forge while
log --show-signature -1 prints no signature line; shortlog output
names Casey with no signature channel; --format='%an|%GS|%GK' yields
"Casey||" (author filled, signature fields empty)
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b123
commit: 2dcb08f
rerun: bash run.sh  # Q3a–c PASS: honesty exists in the format language; nothing invokes it
