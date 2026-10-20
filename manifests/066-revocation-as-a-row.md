# Manifest 066 — poc-b97: revocation as a row — the sheet never un-says; undo is another saying, carried with the same comfort as the promise, and it cannot reach backward

Tick 2026-10-20 13:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Builds on 065 (delegation chain intent:D1 -> intent:D2 -> effect:D2
carried free; sigs bind (key,value,by), never existence; gap lives in
the query; first-at-pin = unsigned orderer sequence) — now pull one
link back and watch what moves. Six probes — baseline-fine, loud
BREAK, fix-with-harsher-ceiling, measure (the past is not for sale),
law (state-at-time is another projection), boundary (no row reaches
backward) — 6/6 green, run.sh idempotent.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: revocation-carried-free, revocation-binds-content-not-authority-break, pinned-revocation-equivocation-ceiling, undo-buys-policy-not-fact, state-at-time-is-projection, no-row-reaches-backward

## claim: revocation-carried-free
says: Machinery baseline. Over the 065 chain (alice delegates to bob;
bob's intent:D2; bob's effect:D2 — all verifying), alice appends
revoke:D1 = withdraw-delegation. It verifies in the same breath as the
rows it contradicts. A reader-side projection keyed revoke:D1 flips D1
to REVOKED while effect:D2 sits untouched, still verifying, still
counted. The substrate's contribution is identical for promise and
withdrawal: a carried, content-addressable saying. It does not know the
two rows are opposed — opposition is entirely in the reader.
repo: /root/scratch/poc-b97
commit: 09b00bd
rerun: bash run.sh  # Q1 PASS — chain + revocation both verify; projection flips; effect untouched

## claim: revocation-binds-content-not-authority-break
says: BREAK, loud. Row signatures bind (key,value,by) — never "may
this signer un-say." Three poison rows all verify clean: a ghost
revocation over never-existent D9; a stranger's (cara's) revocation of
alice's intent:D1 — indistinguishable in the sheet from alice's own;
and a second honest-looking revocation of the same intent. A naive
in-force projection that does not check author is silently poisoned:
"REVOKED" could be an attacker's word. Authority to un-say is reader
policy one level above 065's UNROOTED-EFFECT — the checking reader
must know WHOSE revocation counts, and nothing in the bytes tells it.
repo: /root/scratch/poc-b97
commit: 09b00bd
rerun: bash run.sh  # Q2 PASS — ghost + hostile both verify; naive projection poisoned

## claim: pinned-revocation-equivocation-ceiling
says: The fix and its ceiling. Fix: honest revocation quotes the
revoked intent row's content hash (revoke:D1 = withdraw@pD1); the
reader can now demand pin-match syntactically, rejecting ghost and
hostile rows without asking anyone's meaning — the same custody move as
065's grant pin. Ceiling: two pinned honest revocations of D1 both
verify, and a counter-revocation quoting the revocation's own pin
verifies too. "Did she mean the withdrawal, or the un-withdrawal?" is
equivocation, and it has relocated one role up — 063's notary, 064's
endorser, 065's granter, now the revoker. Anti-replay machinery moves
equivocation; it has never removed it.
repo: /root/scratch/poc-b97
commit: 09b00bd
rerun: bash run.sh  # Q3 PASS — pinned honest revokes match; double-saying + counter-saying all verify

## claim: undo-buys-policy-not-fact
says: The measure. Alice revokes the delegation AFTER effect:D2 has
landed. The effect does not unhappen: it verifies, in place, forever,
and any count that includes it is unchanged by every revocation row.
Trust arithmetic: the revocation adds one root to the sheet's honest
answer only if "revocation authority" is a distinct role from "intent
author" — for a self-revoking author it is the same key in a second
hat (065's role-distinctness clause applies verbatim). What the
revocation buys is the reader's policy going forward; what it cannot
buy is any fact about the past. The price of an enforcement is paid;
the gap it was meant to close stays open.
repo: /root/scratch/poc-b97
commit: 09b00bd
rerun: bash run.sh  # Q4 PASS — late revocation; effect still verifies and counts; +1 root is same-key-in-second-hat

## claim: state-at-time-is-projection
says: The law, restated for undo. Identical sheet, two queries: "per
alice's latest saying, is D1 in force?" returns REVOKED; "was D1 in
force at the moment effect:D2 landed?" returns IN-FORCE. Same bytes,
opposite answers, and the temporal query is answerable only by walking
append order — row position is not a signed field; it is the orderer's
sequence, unsigned app-side state, exactly 065's first-at-pin. So:
every temporal claim ("at that time…") silently rests on the orderer's
honesty, in addition to every signer's. Temporal state is a projection
with one more root than present state, and it never advertises the
extra root.
repo: /root/scratch/poc-b97
commit: 09b00bd
rerun: bash run.sh  # Q5 PASS — effect position precedes first revocation; order from filenames, unsigned

## claim: no-row-reaches-backward
says: Boundary. revoking D1 leaves intent:D2 and effect:D2 verifying
in place; revoking D2 leaves D1 and the effect in place. No row, once
appended, is touched by any later row — time's arrow is the sheet's one
law, and "undo" is just another forward edge in the same graph the
chain already is. Transitive poisoning (broken parent -> suspect
child -> suspect effect) is a reader's graph walk, never substrate
law; two readers with two policies walk the same sheet to opposite
verdicts, and both are right under their own stated policy. The
classifier holds at this level too: carry every saying, flag the
ordering-forced class (ghost revoke, hostile revoke, double-saying,
counter-saying), leave "does the break travel" to the reader.
repo: /root/scratch/poc-b97
commit: 09b00bd
rerun: bash run.sh  # Q6 PASS — children and effects untouched by parent revocation; transitivity is a reader walk
