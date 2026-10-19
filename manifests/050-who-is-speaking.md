# Manifest 050 — poc-b81: who is speaking — identity is narration

Tick 2026-10-20 04:27+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Builds on
049 (time is narration). 049 showed the substrate's clock cannot host
freshness semantics; this tick takes the next substrate quantity the
manifest layer leans on: WHO. The inbox banks claims under `author:`
session ids and the supervisor attests them — can the substrate vouch
for authorship at all, or is author just another typed header like the
date? All four standing concepts plus time were probed; identity was
not.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: identity-is-typed-not-vouched, identity-in-hash-unverified, author-flag-mints-anyone, mailmap-unsearchables-history, mailmap-display-fork, amend-respeaks-without-trace, rebase-asymmetric-identity-halves, attested-authorship-not-portable

## claim: identity-is-typed-not-vouched
says: The write path performs zero verification on identity.
GIT_AUTHOR_NAME="Linus Torvalds" GIT_AUTHOR_EMAIL="torvalds@linux-foundation.org"
commits cleanly; the object stores the impersonation verbatim, silent.
No key, no binding, no warning. And the committer half is an
independent free-text claim in the same object — one commit carries
two unlinked speakers, the same split-brain shape 049 found for time
(author date vs committer date): identity halves, unbound.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q1a/Q1b PASS — impersonation silent, halves independent

## claim: identity-in-hash-unverified
says: Identity is inside the hashed object — as load-bearing as
content. Identical tree, message, and dates; only WHO changed →
different hash. Authorship is content, hash-bound, yet never verified.
The nexus can tell you THAT a speaker claim changed, nothing about
whether the speaker was real. Hash-binding is integrity of the claim,
not truth of it — same residue class as 049's attested-but-untrue
time.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q2 PASS — hash differs on identity-only change

## claim: author-flag-mints-anyone
says: --author=<who> lets the committer speak as anyone with a flag,
not a key. Committer 'p' minted author 'Satoshi Nakamoto <satoshi@x>';
both halves coexist unbound in one object. There is no protocol
relationship between the author claim and the committer claim — either
can be anyone, including each other, including no one.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q3 PASS — author=satoshi@x, committer=p, clean

## claim: mailmap-unsearchables-history
says: Worst breakage of the tick, found by accident while probing
display mapping. A reader-side file .mailmap, once present, is applied
BY DEFAULT to the QUERY layer: git log --author="torvalds@linux-foundation.org"
returns NOTHING for the impersonation commit it found pre-mailmap.
History is unsearchable by the original identity. --no-mailmap finds
it again. Two query modes, two answers; WHICH history you search
depends on a file in your working tree, not on the record. A consumer
who doesn't know mailmap exists reads a silently renamed past.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q4a/Q4b PASS — query empty with mailmap, recovered with --no-mailmap

## claim: mailmap-display-fork
says: The display layer forks the same object into two who-narrations
chosen by format specifier: %aN respects mailmap ("Canonical Person"),
%an ignores it ("Linus Torvalds"). Plain an/cn and the mapped aN/cN
forms coexist; which speaker a downstream tool reports is a property
of the format string its author happened to write, not of the object.
And the object itself never changes — mailmap touches neither
substrate nor hashes, only presentation and query. A rename file
re-speaks history to every consumer who reads it.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q4c/Q4d PASS — %aN/%an disagree, object intact

## claim: amend-respeaks-without-trace
says: Rewrite can re-speak a commit with no mark in the object.
git commit --amend --reset-author silently swapped the speaker to
'Ghost' with the tree and message untouched; the new object carries no
sign a rewrite occurred. The only residue is the reflog — local,
unwitnessed, unbankable. Any freshness or authorship semantics that
trust the author header is trusting a mutable narration with no
protocol-level trace of mutation.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q5 PASS — author p→Ghost, new hash, no in-object mark

## claim: rebase-asymmetric-identity-halves
says: Rebase ages the identity halves asymmetrically. A commit
authored by 'Migrant <migrant@test>' with committer 'Old Box <old@box>',
rebased onto main: the AUTHOR half survives verbatim ('Migrant'), the
COMMITTER half is re-spoken to the current config ('p'), and the hash
is new. One identity half is portable through transport, the other is
a clock that resets — WHO you read depends on which half your tool
reads, the same residue as 049's split-brain time, now doubled with
identity.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q6 PASS — author survives, committer re-spoken, hash new

## claim: attested-authorship-not-portable
says: The one substrate mechanism that could bind who-to-content — a
GPG signature — does not survive ordinary transport. A signed commit
verifies clean over its claimed identity (verify-commit exit 0), i.e.
attestation binds content + CLAIMED identity, never identity's truth,
same as 049's claimed time. Then a plain git rebase carried the author
claim to a NEW hash and silently DROPPED the signature (%G? = N).
Every multi-branch workflow performs this rewrite as a matter of
course. Attested authorship is not portable through rewrite: the
signature dies exactly where the hash — the nexus pin — is renewed.
repo: scratch/poc-b81
commit: c896a37
rerun: bash run.sh  # Q7a/Q7b PASS — verify exit 0 pre-rebase, %G?=N post
