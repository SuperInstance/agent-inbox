# Manifest 020 — poc-b53: flag reach + frozen volume — two shadows of b52

Tick 2026-10-10 05:15+08. Witness: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record:
python 3.12.3, x86_64. Motivation: b52 closed with two live wires —
(a) does the flag's record inherit b40's reach trap (reader-only
write reach on decision records); (b) is frozen-but-legitimate
pre-event delegated volume the absence regime's analog of the blind
tax, decay-typed UNATTESTED. This tick answers both; two attempts,
one in-flight bug each.

claims: b53-flag-reach, b53-frozen-volume

## claim: b53-flag-reach
says: The flag record does NOT inherit b40's reach trap in content.
Its condition (change point precedes every derivable standing
switch) is a pure derivation over the public arrival pattern —
auditor-computable at any time, no write reach needed. Four cells on
the one-writer bank (writers={reader}, challengers' write reach={}):
flagged — the banked flag's content equals the auditor's computed
flag, so the record is redundant, worth exactly its self-typed
signature (b52 P2 class: a field, not a witness); suppressed — the
reader omits the flag record and the auditor's flag STILL fires from
the hole pattern (first public arrival lacking an old-rule record,
cp=100t, panic masked to one period per b52 P1); the banks differ by
exactly the flag record; suppression hides nothing. Over-flag — a
flag whose change point IS derivable (cp=200t, the same-layer alarm)
contradicts the derivable sets; detectable by recomputation. Policy
— the trap binds only the non-derivable residue: the wiring-rule
record's presence is reader-controlled, both chains valid, and a
challenger's contestation is speech with no anchor (b40 B5, zero
bankable bits). Perverse consequence: the flag's bankability (b52
P4) is what makes the trap visible — it converts reader silence into
a standing, bank-checkable demand that only the reader can answer;
the refusal is itself reader-controlled data, unchallengeable except
through the uncheckable channel. In-flight bug (the breakage is the
finding): first draft modeled the flag as CARRYING the change-point
evidence and asserted quiet-honest == quiet-suppressed; it failed —
the effect (the hole) is on the bank regardless of the flag. A
record that is pure derivation is trap-immune in content by
construction; its banked copy adds only self-typed attestation.
repo: scratch/poc-b53
commit: b18e3b2
rerun: python3 flag_decay.py
env: python3.12
metric: verdicts.json; R1 cells {redundant: True, suppression_hides_
nothing: True, over_flag_detectable: True, policy_reader_controlled:
True, speech_on_bank: False}; reach asymmetry True; chain verifies
claimed: flag content is pure derivation over public arrivals;
suppressing the flag record hides nothing (auditor's flag fires from
the hole pattern); over-flagging contradicts the derivable sets and
is detectable; the reach trap binds only the policy record, whose
presence is reader-controlled and whose contestation is speech-only
tolerance: verdicts' directions (trap-negated-for-derivation,
suppression hides nothing, over-flag detectable, policy
reader-controlled, speech not on bank), four R1 cell booleans all
True/False as recorded, chain verification True
artifacts: flag_decay.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: b53-frozen-volume
says: Frozen-but-legitimate pre-event delegated volume IS the blind
tax's analog, with one worsening: it never resolves. At p_hat=1.0
the delegation gate froze GROWTH (b52 P5, flood arm bound maximally
at attest-hand death) but not DECAY: no renewal channel exists
(renewal = the dead hand's prospective co-sign), so usable volume is
monotone non-increasing in t and reaches zero by clock alone —
sweep 8/8 live at t=0, 7/8 at 25t, 2/8 at 40t, 0/8 by 55t, 0/8 at
400t; the counterfactual live attest hand (renewal period 40t) holds
8/8 at t=400. Effective record type drifts ATTESTED -> UNATTESTED
in place, silently: the record bytes are immutable (sha constant
across the drift), the drift is pure world-clock, no hostile act,
and the bank cannot see its own staleness because freshness lives
in key state (b51 F2c) — freshest delegation (issued -3.1t) expires
46.9t, effective type flips by t=48 with no byte changed. The
reader's stale-accept policy is the drift's landing zone: legitimacy
rent, paid by the non-hostile, collected by time. Analog made
precise: blind tax = per-arrival, 1/lam-paced, resolves at m/lam
(200t), cost latency; frozen-volume = per-delegation, B-paced,
resolves NEVER at p_hat=1.0, cost lockout or stale-accept; shared
structure = absence regime charges the non-hostile stream rent, tax
base time x legitimacy. P5's shadow: the freeze is one-sided —
frozen != preserved; frozen = all loss ports closed except time;
absence wins by waiting. In-flight bug: first issuance range [-2B,
0] put the freshest delegations already stale at t=0 and the
'legitimate at freeze' invariant failed; tightened to [-B, 0] —
legitimacy at the freeze moment is by construction.
repo: scratch/poc-b53
commit: b18e3b2
rerun: python3 flag_decay.py
env: python3.12
metric: verdicts.json; R2 sweep monotone to zero, drift_silent True,
live_with_renewal_t400 == 8 == N_DELEG
claimed: usable envelope decays to zero by clock alone at
p_hat=1.0; type drift ATTESTED->UNATTESTED is silent (immutable
record bytes); blind-tax analog holds with the never-resolve
worsening; the P5 freeze is one-sided (growth frozen, decay not)
tolerance: verdicts' directions (decay-typed-unattested, monotone
sweep to zero, renewal counterfactual holds all 8, drift silent,
freeze one-sided), sweep monotonicity, R2 booleans as recorded
artifacts: flag_decay.py, run.out, verdicts.json, README.md
attested: no
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
