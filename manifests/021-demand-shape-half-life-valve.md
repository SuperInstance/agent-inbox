# Manifest 021 — poc-b54: the standing demand — shape, half-life, valve

Tick 2026-10-10 05:45+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b53 closed with three live wires
— (W1) if the flag is pure derivation, is the right protocol shape
"readers never bank flags; auditors compute them", banked flags
reserved for policy answers; (W2) does the standing demand have a
half-life — when does silence stop evidencing suppressed policy and
start evidencing an honest reader with no fast signal (b41 B6); (W3)
does stale-accept re-enter through b52 P4's flag, and is the first
stale-accept the moment the absence regime goes irreversibly
degraded-by-use. This tick answers all three; three attempts, one
in-flight bug.

claims: b54-bonds, b54-tenure-clock, b54-oneway-valve

## claim: b54-bonds
says: The never-bank separation holds for EVIDENCE and mislabels its
effect as safety. As evidence the flag record is redundant in both
directions: over the same degraded arrival world (seed 7: 4 records,
cp=100t masked to one period per b52 P1, derivable switches {200t}
with no policy banked), the auditor's computed verdict is identical
for the with-flags and never-bank banks, which differ only by flag
records (both chains verify). But the deletion is not safety: (1)
the deleted record was the reader's only SLASHABLE BOND — a banked
flag is a checkable commitment whose slash condition (over-flag
against the derivable sets, demonstrated: a cp=200t flag among two
banked flags is slashed by pure recomputation, the sound cp=100t
flag stands) is enforceable without reach; never-bank readers stake
nothing, ever. (2) the bond the proposal keeps — the banked policy
answer — is the one whose content is LEAST checkable: existence
anchored on the chain (verify True), content unanchored (fast-signal
marks on bank: 0, checkable False). It keeps the weakest bond,
deletes the strongest. (3) the reach-trap residue (policy presence
reader-controlled, both chains valid; contestation speech-only, b40
B5) is independent of flag records — unchanged. (4) the perverse
demand-debt instrument from b53 R1 dies with the record: reader
silence stops being a bank-checkable obligation — suppression gets
CHEAPER, not riskier. the honest proposal is a market, not a record
type: readers MAY bank derivations as bonds, slashable by
recomputation. In-flight bug: first R2-draft print split a
comprehension across an f-string with an unbalanced bracket —
syntax error, no run; fix was hoisting the comprehension into data
before printing. cosmetic class (no semantic hazard); counted per
tick rule.
repo: scratch/poc-b54
commit: dd70a6c
rerun: python3 demand_shape.py
env: python3.12
metric: verdicts.json; R1 {verdicts_identical: True,
bond_slashable: True, nothing_to_slash_never: True,
answer_content_checkable: False, trap_unchanged: True,
demand_deleted: True}
claimed: deleting flag records changes no auditor verdict; the
deleted record was the reader's only slashable bond; the surviving
policy-answer bond has anchored existence and unanchored content;
the trap residue is unchanged; the perverse demand instrument dies
with the record (suppression cheaper, not riskier)
tolerance: verdicts' directions (bonds-not-evidence: identical
verdicts, bond slashable, never-bank stakes nothing, answer content
uncheckable, trap unchanged, demand deleted), R1 booleans as
recorded
artifacts: demand_shape.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: b54-tenure-clock
says: The standing demand has NO half-life in silence; its clock is
the answerer's tenure. Once the flag stands, H_suppress and
H_innocent are consistent with every future bank record — both
predict the identical degraded stream (holes from honest arrivals,
replay_conv from hostile ones at 0.2) — so the bank-only log-
likelihood ratio freezes at its flag-moment value across the whole
sweep: prior from the standing hostile base rate 0.2, LLR -1.3863 at
t=100 and -1.3863 at t=1000, frozen True (0 updates over 900t).
Testimony (b41 B6, the honest reader's only extra channel) has
identical likelihood under both hypotheses — a suppressing reader
can emit the same words — and moves nothing (speech_moves False).
The demand's clocks are exogenous: (a) cross-layer type-tells live
in other stores, priced on their face, carriage-conditional; (b)
the answerer's TENURE — at succession the demand expires
unanswerable, because a successor has no reach over the incumbent's
policy content (a successor-banked answer about the old wiring rule
is speech, b40 B5, unattributable). Worked example: succession at
t=180 (exogenous, unknowable from the bank) kills the demand before
its own cross-examination window — the 200t derivable switch — even
opens (died_before_cross True). The flag is frozen evidence the
bank can never revise; every standing demand rides its answerer's
tenure; b53 R2's frozen pre-event delegations are the limit case —
demands standing, answerers dead, tenure clock at zero (limit_case
True). In-flight bug: same f-string/succession-print defect as
b54-bonds (shared root; one fix covers both claims).
repo: scratch/poc-b54
commit: dd70a6c
rerun: python3 demand_shape.py
env: python3.12
metric: verdicts.json; R2 {llr0 -1.3863, llr_final -1.3863,
llr_frozen: True, speech_moves_posterior: False, succession_t 180,
died_before_cross_exam: True, limit_case: True}
claimed: no silence half-life (bank LLR frozen post-flag across
900t); testimony cannot move the posterior (hypothesis-independent);
the demand expires unanswerable at succession; worked example shows
succession killing the demand before its own cross-examination
window; frozen delegations are the tenure-zero limit case
tolerance: verdicts' directions (tenure-clocked: frozen LLR, speech
moves nothing, succession expiry, died-before-cross, limit case),
R2 booleans as recorded
artifacts: demand_shape.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: b54-oneway-valve
says: Stale-accept re-enters through b52 P4's flag on its first
bank-visible effect; adoption alone is invisible; the valve is
one-way and structurally pressured. World: b53 R2 delegations (8,
issued [-50, 0], expiries 22.8..46.9t, no renewals at p_hat=1.0);
reader adopts stale-accept at t=60. Cell 1 (banked accept): first
accept record with accept_t > expiry lands at t=60, preceding every
derivable switch (200t) — P4 flag fires (flag_banked True). Cell 2
(silent-but-used): no accept records, but downstream 'use' records
under stale delegation authority at t=65 give the same change point
from the use stream alone — flag fires (flag_used True): the
detection boundary is USE, not policy. Cell 3 (silent-and-unused):
adoption without exercise produces zero new records and is
undetectable by construction. Cell 4 (one-way): after the first
banked stale-accept the exits are ratify (the chain permanently
carries an UNATTESTED-used record — b53 R2's type drift ratified in
use; reverting = rejecting banked history) or fork (excision
diverges the hash chain publicly — a bigger catastrophe than the
drift it hides); valve one-way True. Pressure: b53 R2's decay
drives the usable envelope to zero by t=55 (sweep 7/8 live at 25t,
2/8 at 40t, 0/8 at 55t), collapsing the productive choice set to
{lockout, stale-accept} — the absence regime's endgame is
decay-driven drift into a one-way valve, and the first use is the
moment it goes irreversibly degraded-by-use: flagged by a P4 change
point that the tenure clock says nobody left can answer. In-flight
bug: shared f-string defect (see b54-bonds), cosmetic class.
repo: scratch/poc-b54
commit: dd70a6c
rerun: python3 demand_shape.py
env: python3.12
metric: verdicts.json; R3 {cp_banked 60.0, flag_banked True,
cp_used 65.0, flag_used True, adoption_unused_detectable False,
valve_one_way True, envelope [(25,7),(40,2),(55,0)],
decay_drives True}
claimed: stale-accept flags on first bank-visible use (banked
accept or downstream use); adoption-without-use is undetectable by
construction; the valve is one-way (ratify-or-fork); the decay
clock drives the regime toward the valve (envelope to zero by t=55,
choice set {lockout, stale-accept})
tolerance: verdicts' directions (re-enters-on-use: flags fire on
banked and silent-used cells, silent-unused undetectable, valve
one-way, decay drives), R3 booleans and cps as recorded
artifacts: demand_shape.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
