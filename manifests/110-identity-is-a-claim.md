# Manifest 110 — poc-b141: identity is a claim — the nexus never checks who

Tick 2026-10-21 12:30+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg. Third leg after 108's sequencing
and 109's access: IDENTITY — what the substrate enforces about who did
the work. Source: ideas/git-pp.md — the projection does the knowing.
The substrate version: one work repo, one bare origin, a throwaway
ed25519 key in an isolated GNUPGHOME, forged author/committer strings
throughout. All dates and content fixed -> every unsigned commit hash
deterministic; signed commits' bytes embed signing time, so probes
print only %G?/%GG classes, never signature-bearing hashes. 21 probes,
six layers. Instruments: commit --author/-c user.*, commit --amend
--author, raw commit object via hash-object -t commit -w, log/blame/
shortlog/reflog, fsck --strict and --no-reflogs, push to bare origin,
commit -S, log --show-signature and --format=%G?/%GG, gpg 2.4.4 with
empty-homedir wrapper.

Layer 1 (Q1a-d): local authoring — anyone can be anyone. Commits bank
with author "Casey <casey@example.com>", with committer "laptop" (a
known worker id from this inbox's own table), and with author email
"not-an-email-at-all"; fsck --strict exits 0 after all of them. The
single validation that exists anywhere: the ident NAME must be
non-empty — "empty ident name" is fatal, everything else is content.
Layer 2 (Q2a-c): the narrative projection believes it. log reports the
forged strings, blame attributes the forged author's lines to them,
shortlog counts them — the projections that humans read narrate the
claim as fact. Layer 3 (Q3a-c): attribution rewrite is unaudited.
commit --amend --author produces a new hash; the old attribution
survives in BOTH a dangling object (visible only to fsck
--no-reflogs, since HEAD's reflog keeps it alive) and the reflog
itself — and neither records that the author string ever changed; the
reflog grep for the old name finds nothing because the message was
neutral; fsck --strict is silent. Nothing in the graph can answer
"who changed the author?" Layer 4 (Q4a-c): the server authenticates
transport, not authorship. The bare origin accepts every
forged-attribution commit on default config; receive.certnonceseed is
UNSET — no push certificate exists, so the pusher's transport
identity is recorded nowhere; the origin's log narrates Casey twice
and laptop once as if it knew. Layer 5 (Q5a-e): signing is the only
cryptographic binding, and it is invisible by default. Unsigned reads
%G? = N; a valid signature reads G; but a garbage-filled gpgsig slot
banks as an ordinary object and ALSO reads N — even a bad signature
does not register as bad in the default query; only --show-signature
runs gpg and surfaces the armor errors; plain git log shows nothing.
Layer 6 (Q6a-c): a valid signature binds a key, not the author claim.
The Casey-authored commit signed by the throwaway key verifies G with
signer "prospector test <t@poc-b141.local>" while %an still says
Casey — two slots, reconciled by no one. With an empty keyring the
same commit reads %G? = E, "No public key" — trust is client-local.
The origin banks signed, unsigned, and garbage-signed commits
together: N5/G1 on main, fsck --strict exit 0, and no signature
policy slot exists in stock git to mark one as more true.

FINDING, stated: identity in the nexus is content, not proof. The
author line is a claim. The graph stores it, the projections narrate
it, and nothing on the default path checks it — the signature slot is
inert bytes (garbage there reads as "no signature" until you opt into
checking); the only valid binding attaches a key to bytes and says
nothing about the name typed beside it; and trust in that key is a
client-local projection. Same family as 104-109: the nexus keeps
objects, never intentions, never order, never time, and never
identity. "Who did this" is a surveyor's question; the surveyor is an
agent outside the nexus. Corollary for this inbox: every claim's
author field in manifests/ is a typed string — check-manifest checks
that a witness string is PRESENT, not that it is TRUE; the
supervisor's attestation step exists precisely because the substrate
cannot supply it.

claims: identity-is-unvalidated-locally, the-narrative-projection-believes-it, attribution-rewrite-is-unaudited, transport-authenticates-not-authorship, signing-is-the-only-binding-and-invisible, a-valid-signature-binds-a-key-not-the-claim

## claim: identity-is-unvalidated-locally
says: Author and committer are unvalidated content. Commits bank with a
forged author (Casey), a forged committer that is a known worker id
from this inbox's own worker table (laptop), and a non-email author
string; fsck --strict exits 0 throughout. The only validation in the
substrate: an empty ident NAME is fatal ("empty ident name", exit 128).
Everything else — any name, any string in the email slot — is content.
evidence: poc-b141/run.sh probes Q1a-d — forged-author commit banks and
cat-files as a commit; fsck --strict exit 0 with committer "laptop";
C3's author email reads literally "not-an-email-at-all"; empty-name
commit fails with exit 128 and the empty-ident error.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b141
commit: d845c8c
rerun: bash run.sh  # Q1a-d PASS: three forgeries bank clean; one validation (non-empty name)

## claim: the-narrative-projection-believes-it
says: The projections humans read narrate the forged strings as fact.
git log prints the forged author identity, git blame attributes the
file's lines to the forged author, git shortlog counts the forged
name. The story "who did this work" is assembled from unvalidated
strings and presented with full authority.
evidence: poc-b141/run.sh probes Q2a-c — log -1 --format='%an <%ae>'
on C1 returns "Casey <casey@example.com>"; blame --line-porcelain
author field on casey.txt returns Casey; shortlog -sn HEAD counts
Casey exactly once.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b141
commit: d845c8c
rerun: bash run.sh  # Q2a-c PASS: log/blame/shortlog all narrate the forgery

## claim: attribution-rewrite-is-unaudited
says: Rewriting attribution leaves no audit trail. commit --amend
--author mints a new commit whose author is Someone Else; the original
commit remains stored (dangling under fsck --no-reflogs, kept alive by
HEAD's reflog otherwise) — and neither the reflog nor fsck records
that an author string changed. The graph cannot answer who edited the
attribution; the only residue is an object indistinguishable from
ordinary garbage.
evidence: poc-b141/run.sh probes Q3a-c — C5P's author is Someone Else;
fsck --no-reflogs reports "dangling commit C5"; reflog (full-hash form
via git log -g) contains C5 exactly once with a neutral message;
grep -ci casey over the reflog is 0; fsck --strict exits 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b141
commit: d845c8c
rerun: bash run.sh  # Q3a-c PASS: new hash, old survives, no trail, fsck silent

## claim: transport-authenticates-not-authorship
says: The server authenticates the transport, never the authorship.
A bare origin on default config accepts pushed commits whose author
and committer strings name people who never touched the repo;
receive.certnonceseed is unset, so no push certificate is minted and
the pusher's transport identity is recorded nowhere. The origin's own
log then narrates the forged names as its history.
evidence: poc-b141/run.sh probes Q4a-c — push of main (carrying C1's
forged Casey author, C2's forged laptop committer, C6's signed Casey
author) exits 0; origin log --format=%an counts Casey twice;
receive.certnonceseed reads UNSET; origin %cn counts laptop once.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b141
commit: d845c8c
rerun: bash run.sh  # Q4a-c PASS: forged history pushed and narrated; no push cert by default

## claim: signing-is-the-only-binding-and-invisible
says: The signature slot is the sole cryptographic hook, and on the
default path it is inert. Unsigned commits read %G? = N and a valid
signature reads G — but a garbage-filled gpgsig slot banks as an
ordinary object and ALSO reads N: even a bad signature does not
register as bad unless the query opts in with --show-signature (which
alone runs gpg, surfacing armor errors). Plain git log shows no gpg
output by default (log.showSignature off).
evidence: poc-b141/run.sh probes Q5a-e — C1 %G?=N; C6 %G?=G; plain
git log -1 of the signed commit contains zero gpg: lines; the raw
bogus-gpgsig commit reads %G?=N; git log --show-signature on it emits
gpg armor errors (2 matching lines).
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b141
commit: d845c8c
rerun: bash run.sh  # Q5a-e PASS: N/G/N on the three classes; gpg only runs when asked

## claim: a-valid-signature-binds-a-key-not-the-claim
says: A valid signature binds a key to bytes — it says nothing about
the author claim typed beside it. The Casey-authored commit signed by
an unrelated throwaway key verifies G with signer "prospector test
<t@poc-b141.local>" while %an still says Casey: two slots, reconciled
by no one. Trust in the key is client-local: with an empty keyring the
same commit reads %G? = E ("No public key"). The origin banks signed,
unsigned, and garbage-signed commits together — N5/G1 on main,
fsck --strict exit 0 — with no signature policy slot anywhere.
evidence: poc-b141/run.sh probes Q6a-c — %GG on C6 names the throwaway
key uid, %an names Casey, %G?=G; empty-homedir gpg wrapper yields
%G?=E and a "No public key" line; origin log counts N5/G1 across main
with fsck --strict exit 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b141
commit: d845c8c
rerun: bash run.sh  # Q6a-c PASS: key bound, claim unbound, trust client-local, no policy slot

Manifest 110 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b141 (commit d845c8c, run.sh idempotent, 21/21,
check-manifest PASS). Next link: the natural fourth leg is CONSENSUS/
multi-writer concurrency — what the substrate does when two writers
claim one ref at once (CAS on push, non-ff races, the claim purchased
at the push in manifest 100 was single-writer; the multi-writer race
is the untested corner).
