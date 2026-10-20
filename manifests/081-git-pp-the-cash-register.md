# Manifest 081 — poc-b112: git-pp. The cash register — absorbed cognition leaves the shared record

Tick 2026-10-20 21:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing-list essay git-pp.md: git is a content-addressable graph
database; every tool — filesystem toolkit, GitHub, git.pp — is a
projection of the thing, and the rendering decides who can use it. The
calculator parable: each generation leaves the OPERATION unchanged and
moves cognition from operator into the machine (scratch paper, abacus,
calculator, the cash register that counts change back in
hundreds/fifties/twenties). "Each body gets to be simpler than the
system it participates in, because the projection is doing the knowing."
Model: demo/ is a drawer graph — every commit transacts against
drawer.json (counts per denomination). register.py is the projection;
its denomination table is COMPILED INTO THE RENDERER — that compiled
table is the absorbed cognition, exogenous to the graph. clerk.sh runs
a six-sale day with zero arithmetic. Four probes, 4/4 behaved as
theorized, run.sh idempotent (double run byte-identical). Layer 1 (Q1):
operation unchanged — register balance at genesis == independent raw
walk, 1550 == 1550, zero shared code; the projection renders, the graph
decides. Layer 2 (Q2): cognition absorbed — clerk.sh contains no
arithmetic operator, and an independent simulator replaying the day
from genesis lands byte-identical; the clerk really is simpler than the
system, exactly as essayed. Layer 3 (Q3): the denomination boundary —
on the no-pennies branch the drawer holds zero 1s; change-of-1 gets
REGISTER CANNOT RENDER while balance 990 sits complete in the graph; a
clerk WITH arithmetic just hands the 5 and owes. The money is present,
the slot is not. Layer 4 (Q4): THE FINDING — re-denomination moves the
drawer to a currency with 200s and 2s; the register renders 1300
against the raw walk's 1940, silently dropping the unknown coins, and
no byte in the graph flags the renderer. The announcing commit exists
('redenomination: 200 and 2 enter circulation') but the register
doesn't read messages — readers do; every register on earth rebuilds
while the database is unchanged. THE FINDING, stated: cognition
absorbed into the renderer is cognition REMOVED FROM THE SHARED RECORD.
The graph stores every amount faithfully and no arithmetic at all;
arithmetic is compiled per-renderer, and each renderer's table is
exogenous to the substrate. So 'the projection does the knowing' means
the knowing is exactly the part that does not travel with the database
— and whether a rendering is right is checkable only by a second
implementation, reader-side, one layer up. Same relocation as 080
(pairing is reader-side), 079 (rightness reader-side), 078 (the beam
lives in the reader), 046 (the nexus is empty): every layer of
'knowing' the essays celebrate is real, and each lives outside the
substrate the moment you ask the substrate to store it. The cash
register could absorb arithmetic only because denominations change once
in generations — absorption is a loan, and the fixed part is the
collateral.

author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no

claims: operation-unchanged-across-projection, cognition-absorbed-clerk-is-simple, denomination-boundary-no-slot, absorbed-cognition-leaves-the-shared-record

## claim: operation-unchanged-across-projection
says: The essay's first clause, verified mechanical: the operation does
not change across renderings. The register's balance at genesis and an
independent raw walk (zero shared code, no denomination filter, plain
python sum over the same drawer.json) agree — 1550 == 1550. Whatever
the projection does to the rendering, the graph underneath decides;
agreement below language, the hash as treaty.
repo: /root/scratch/poc-b112
commit: 7a0c30b
rerun: bash run.sh  # Q1 PASS — register balance 1550 == raw walk 1550

## claim: cognition-absorbed-clerk-is-simple
says: The calculator parable's core, verified: the body gets to be
simpler than the system because the projection does the knowing.
clerk.sh runs a six-sale day and contains zero arithmetic operators —
no $((, no expr, no bc, no awk, no python -c. Every cognition (what is
the change, which coins, how many) is the register's. And the
absorption is honest: an independent simulator replaying the day from
genesis lands byte-identical to the register's HEAD drawer. The
cashier really does get to know less, and the commerce still closes.
repo: /root/scratch/poc-b112
commit: 7a0c30b
rerun: bash run.sh  # Q2 PASS — clerk.sh arithmetic-free; independent replay byte-identical

## claim: denomination-boundary-no-slot
says: The boundary of absorbed cognition, probed: on the no-pennies
branch the denomination TABLE is unchanged but the drawer holds zero
1s. Change-of-1 exits REGISTER CANNOT RENDER while balance 990 sits
complete in the graph and a 5 waits on the tray. The projection's
compiled table is the fixed part; questions with no slot in it cannot
be rendered no matter how much money the database holds. A clerk WITH
arithmetic steps outside the register and settles it (hand the 5, owe
1) — the absorbed cognition's boundary is exactly the compiled table,
and crossing it means re-growing in the body what the machine had been
doing.
repo: /root/scratch/poc-b112
commit: 7a0c30b
rerun: bash run.sh  # Q3 BREAK — change-of-1 CANNOT RENDER; balance 990 present; no slot in the table

## claim: absorbed-cognition-leaves-the-shared-record
says: THE FINDING. Re-denomination moves the drawer to a currency with
200s and 2s; the register — table compiled before — renders 1300
against the raw walk's 1940 and no byte in the graph flags the
renderer. The announcing commit exists ('redenomination: 200 and 2
enter circulation') but the register doesn't read messages; readers do.
The graph stores every amount faithfully and no arithmetic at all —
arithmetic is compiled per-renderer and the table is exogenous to the
substrate, so 'the projection does the knowing' means the knowing is
precisely the part that does not travel with the database. Whether a
rendering is right is checkable only by a second implementation,
reader-side, one layer up: same relocation as 080 (pairing is
reader-side), 079 (rightness reader-side), 078, 046. The cash register
could absorb arithmetic only because denominations change once in
generations; absorption is a loan and the fixed part is the
collateral.
repo: /root/scratch/poc-b112
commit: 7a0c30b
rerun: bash run.sh  # Q4 BREAK/FINDING — register 1300 vs raw 1940; silent; only the second implementation catches it
