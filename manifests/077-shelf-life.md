# Manifest 077 — poc-b108: shelf life. A surveyed-clear row is a negative with a date, and calm water goes stale

Tick 2026-10-20 19:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Direct continuation of 076, which priced the repair for the
witness-mark hole: "a surveyed-clear row, a negative nobody is
compelled to write." This tick asks whether the repair HOLDS. A
surveyed-clear row carries a date; water does not stay calm; safety is
a perishable good. The substrate stores perishables but cannot enforce
freshness — and the TTL that decides freshness lives outside the
rows. Six probes, 6/6 green, run.sh idempotent (verified by double
run). The breakage is twofold: two readers verify the same row and
disagree about safety (Q3), and a duty roster that assigns the
re-survey does not perform it (Q4). The finding: safety is a function
of (row, reader-date, freshness-policy) — never the row alone — and
the perishable half of the chart is the calm half: pain is
shelf-stable, calm expires even when rowed.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: fresh-survey-reads-safe-in-ttl, stale-survey-must-not-read-safe, ttl-is-unrowed-convention-readers-disagree, duty-roster-does-not-perform-itself, reader-choice-leaves-no-row, pain-is-shelf-stable-calm-is-perishable

## claim: fresh-survey-reads-safe-in-ttl
says: Machinery baseline. Builder A surveyed q3 clear on 2026-10-18
(row surveyed:q3:2026-10-18, cleared-by sess-builder-A, sig verifies
claim|by|key|value). Reader R on 2026-10-20 under the 30-day freshness
convention reads age 2 ≤ 30, types FRESH-CLEAR, prices 0 expensive
probes at q3. The repair from 076 works while the survey is young.
repo: /root/scratch/poc-b108
commit: c43e227
rerun: bash run.sh  # Q1 PASS — FRESH-CLEAR, sig verifies, 0 probes priced

## claim: stale-survey-must-not-read-safe
says: The same bytes, thirty days later, must not read safe. Reader on
2026-11-18: age 31 > 30 → STALE. The reader re-types q3 as uncharted
and re-prices the expensive probe — the survey's amortization is
voided by the calendar, not by any new information. The row still
verifies cryptographically throughout; only its DATE saves the reader.
repo: /root/scratch/poc-b108
commit: c43e227
rerun: bash run.sh  # Q2 PASS — STALE at age 31; reader treats q3 as uncharted again

## claim: ttl-is-unrowed-convention-readers-disagree
says: THE BREAKAGE, first half. The row carries cleared-by, method, a
date — and NO TTL. Reader-strict (TTL=7) and reader-lax (TTL=365) both
verify the identical q3 row on 2026-10-26 (age 8): strict types STALE,
lax types FRESH-CLEAR. Two signatures check out; two safety verdicts
come out. Freshness policy is unrowed convention, so "is q3 safe?" has
no answer at the row layer — the disagreement is invisible to the
substrate and visible only to readers who brought the same policy.
repo: /root/scratch/poc-b108
commit: c43e227
rerun: bash run.sh  # Q3 PASS/BREAK — same bytes, both sigs OK, verdicts STALE vs FRESH-CLEAR

## claim: duty-roster-does-not-perform-itself
says: THE BREAKAGE, second half — the conservation law, seventh
instance, at the meta layer. The obvious fix is to COMPEL the
re-survey: A rows a duty assignment (duty:q3:re-survey, assignee
sess-builder-B, effective 2026-11-17, the day the survey expires). On
2026-11-18 the duty row exists and the performed re-survey row does
not — the seam reads as unsurveyed plus one extra row. The assignment
attests that somebody was compelled to write, not that the writing
happened. The roster is itself calm water: it prices exactly the rows
somebody was forced to write, and performance is a row nobody owed.
repo: /root/scratch/poc-b108
commit: c43e227
rerun: bash run.sh  # Q4 PASS/BREAK — duty:q3 row present, zero 2026-11 survey rows, verdict STALE/0

## claim: reader-choice-leaves-no-row
says: THE FINDING. At a stale seam the reader has exactly three moves —
trust-stale (the chart lies quietly, the probe stays unpriced),
re-survey-now (pay the probe the survey was amortizing; the mark
economics inverted), carry-forward (write a fresh surveyed-clear, which
is just a new survey). All three are reader-side acts; deliberation
writes nothing, and the substrate endorses none of them. Safety is a
function of (row, reader-date, freshness-policy) and never of the row
alone. The shelf life of a negative row is exactly the interval
someone is compelled to re-pay for it.
repo: /root/scratch/poc-b108
commit: c43e227
rerun: bash run.sh  # Q5 PASS/FINDING — sha256 of the survey row identical before/after the choice

## claim: pain-is-shelf-stable-calm-is-perishable
says: The asymmetry that sharpens 076's bias finding. The q1 stop-mark
(a rock, pain) is load-bearing at ANY reader date — rocks persist, the
mark never expires. The q3 surveyed-clear (calm) expires. So the
chart's remembered half is permanent and its calm half is perishable
even when somebody paid to row it: forgetting is the default, and
remembered-calm decays on its own. The conservation law does not just
bias the chart toward pain; it makes pain the only shelf-stable good.
repo: /root/scratch/poc-b108
commit: c43e227
rerun: bash run.sh  # Q6 PASS — q1 mark verifies and loads at any date; q3 survey expired
