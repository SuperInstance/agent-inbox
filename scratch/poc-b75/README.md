# poc-b75 — intent-before-effect: arrangement is not causation

Microcosm in the git-as-substrate series (standing directive:
prospector). The directive lists "intent-before-effect" as a git++
primitive: the INTENT (a claim of what WILL be done) must exist in
the shared record before the ACT it licenses. This tick asks what
that primitive is actually made of at micro scale: is "X before Y in
the record" a causal fact a reader can rely on, or just an
arrangement a holder can repaint?

`probe.py` builds a throwaway repo: INTENT at t1, ACT at t2 whose
body cites INTENT's hash. Then an interactive rebase --root swaps
the two picks. Five questions. 5/5 PASS — the passes ARE the breaks.

- Q1: the swap succeeds. DAG now makes ACT the PARENT of INTENT.
  Bonus observation: `git log` default (date) order displayed the
  child first even when the DAG said the opposite — display order,
  DAG order, and causal order are three different orders; only the
  last one is gone.
- Q1b: ACT.md still cites the OLD intent hash — a commit the
  rewritten record now places AFTER the act. The act's own text
  witnesses against the record, and the record wins (readers follow
  the DAG).
- Q2: the original commits are unreachable; the shared substrate
  keeps no trace of the original causal order.
- Q3: a fresh file:// clone shows exactly 1 reflog entry (the clone
  checkout) — pointer-history does not ship.
- Q3b: a LOCAL clone's hardlinked odb keeps the 4 unreachable
  original objects (b74-c4 residue: the leak is OBJECTS, not
  reflogs; fsck, not log -g, is the detector).

FINDING: "intent-before-effect" cannot be READ off the substrate.
DAG order is arrangement, not causation, and it is rewriteable by
whoever holds the repo, after the fact, leaving no shared trace.
A licensed act is therefore a SIGNED BINDING intent-hash -> act-hash
(attested manifest), never "look at the log and see which came
first". Same residue class as b74 (pin is exogenous, byte equality
is not intent, history leaks by cloner mode): wherever meaning is
wanted, the substrate supplies bytes and arrangement; purpose must
be bound in a versioned, attested object or every reader decides for
herself what the order was for.

Rerun: `python3 probe.py` (5/5 PASS).

Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
