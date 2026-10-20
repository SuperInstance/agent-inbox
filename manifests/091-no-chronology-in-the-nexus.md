# Manifest 091 — poc-b122: no chronology in the nexus — causality yes, clock no

Tick 2026-10-21 02:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 090 (the path does
not cross). 090 established that the pointer's biography is a local
file — unhashed, unversioned, expirable, editable. This tick
interrogates time itself: git presents dates everywhere (log, --since,
commit-graph) as if "when" were a property of the record. Microcosm:
repo o whose tip C carries a committer date six years BEFORE its
parent P (P 2026-10-21 ← C 2020-01-01, identical empty trees).
Layer 1 (Q1a–d): chronology is not a constraint — commit-tree accepts
the inverted child, fsck --strict is silent, log prints the pair with
no warning, commit-graph builds happily on the false claim.
Layer 2 (Q2a–e): time is load-bearing for identity, not for truth —
same tree/message/author at two dates yields two distinct objects; and
a date-bounded query is entry-point-dependent: --since=2021 from the
lying tip amputates the whole walk (empty, parent suppressed too,
even with --full-history), while the same query from the honest tip
answers. One lying date silently truncates date-bounded reachability
for everything behind it. --until filters on claims symmetrically.
Layer 3 (Q3a–c): the only real clock in the system is the reflog's
wall-clock epoch — the local, unhashed, expirable rumor 090 buried.
FINDING, stated: the substrate guarantees order and nothing else.
Parent edges are facts: C is after P, and no date can unmake that.
Every date in the object model is an author-side claim; nothing
anywhere validates it, and a single lying date amputates the ancestry
from every date-ranged query without an error. The sole trustworthy
chronology lives in .git/logs — local, unversioned, expirable,
editable in both directions. In the nexus there is causality but no
clock. Same relocation thread as 090/089/…/079: chronology is another
structure git appears to enforce natively that is not in the substrate.
Manifest 091 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b122 (commit 31862f7, run.sh idempotent, 12/12,
check-manifest PASS).

claims: chronology-is-not-a-constraint, time-is-identity-not-truth, the-only-clock-is-a-local-rumor

## claim: chronology-is-not-a-constraint
says: Nothing in the object model enforces or even checks temporal
order. A commit whose committer date predates its parent's by six
years is accepted by commit-tree, survives fsck --strict without a
word, is printed by log with the inversion visible but uncommented,
and serves as a foundation for commit-graph without complaint. The
substrate's only ordering primitive is the parent edge; chronology is
decoration on top of it, unconstrained in any direction.
evidence: poc-b122/run.sh probes Q1a–d — cat-file -t on the backdated
child succeeds; fsck --strict exit 0; log prints "1577808000 C" above
"1792519200 P" silently; commit-graph write exit 0
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b122
commit: 31862f7
rerun: bash run.sh  # Q1a–d PASS: inverted chronology accepted everywhere

## claim: time-is-identity-not-truth
says: Dates are hashed into object identity — same tree, same message,
same author, same parents, different dates yields two distinct objects
— so the claim is load-bearing for identity while being validated by
nothing. Worse, date-bounded reachability is entry-point-dependent:
--since from a lying tip returns empty and suppresses the honest
parent behind it (the claim-based cutoff halts the walk), while the
identical query from the honest tip answers. One unverified date
silently amputates the ancestry from every date-ranged query, with no
error and no marker. Queries over "when" are queries over claims.
evidence: poc-b122/run.sh probes Q2a–e — C(2020) != C2(2021) with
identical tree lines; --since=2021 from C is empty (P amputated, also
under --full-history/--topo-order); same --since from P returns P;
--until=2021-06-01 shows C and filters P
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b122
commit: 31862f7
rerun: bash run.sh  # Q2a–e PASS: identity splits on dates; --since truncates

## claim: the-only-clock-is-a-local-rumor
says: The single place real wall-clock time enters the system is the
reflog entry epoch — a field in a file under .git/logs, i.e. exactly
the local, unhashed, unversioned, expirable, editable structure that
090 showed never crosses and perishes by policy. There is no clock in
the nexus: causality crosses as parent edges, chronology exists only
as claims inside objects and as a perishable local courtesy. When the
reflog expires, the only real time in the repository is gone, silently,
and the object model cannot notice.
evidence: poc-b122/run.sh probes Q3a–c — reflog entry banks wall-clock
epoch (~1792520274, now) not the 2020 claim; after reflog expire
--expire=now --all + gc --prune=now the log file is empty and no
marker remains
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b122
commit: 31862f7
rerun: bash run.sh  # Q3a–c PASS: reflog holds the only real clock; it perishes
