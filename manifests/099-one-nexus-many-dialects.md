# Manifest 099 — poc-b130: one nexus, many dialects — rendering is local, the graph is mute

Tick 2026-10-21 06:20+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, capstone of the dissolving series. 091–098 removed the
eight everyday proper nouns from the nexus one at a time: dates,
authors, merges, files, branches, tags, remotes, HEAD. This tick asks
the residual question — why was that safe? Microcosm: one bare nexus
(3 commits, main + topic, fixed timestamps), three clones, each viewer
speaking a different local dialect — renamed branches (trunk, maître),
differently-named lightweight tags (v1, primus), different log formats,
different timezones, and one costume string injected beside a true
hash. Plus a second clone pair where the SAME commit gets annotated
tags named v1.0 and release-one, to test where dialect ends.
Layer 1 (Q1a–d): one graph renders as three byte-distinct texts under
three dialect configs while all three object digests equal the nexus
digest. Layer 2 (Q2a–d): ref vocabulary is free — three names for one
tip resolve to one object id, renaming moves zero object bytes, and
the dialect name exists ONLY as a filename in refs storage: ref file
CONTENT is a bare graph hash, never the name; lightweight tag names
are dialect too. Layer 3 (Q3a–d): the edge — an annotated tag
objectifies its name. Two names for one commit produce two distinct
tag objects differing ONLY in the name line; the digest moves;
vocabulary entered bytes. Layer 4 (Q4a–d2): the rendering is
unaccountable — two formats give two outputs over one digest; a
costume string ("By: Santa Claus") prints beside a true hash with no
mark of which is which (costume absent from the store, the three true
author lines present); the same epoch renders two wall-clock strings
under two timezones while --date=raw ignores the local timezone; and
omission is free — oneline never shows a body the object carries.
Layer 5 (Q5a–e): synthesis — every dialect token is absent from object
bytes; ref-dialect viewers still equal D0; and the bonus finding:
after the annotated tag refs are deleted, the named object PERSISTS
unreachable — the digest stays moved until gc --prune=now returns both
stores to D0. Objectification is one-way until garbage collection.
FINDING, stated: the dissolving series was safe because the graph was
always already mute. Every proper noun is applied at read time by
local machinery; rendering is dialect, and the reader cannot tell from
any rendering which parts are graph and which are costume. The one
leak is objectification: the moment the substrate makes an object of a
name, the dialect becomes content — enterable, persistent, and
purgeable only by gc. git.pp's lesson stands sharpened: keep
vocabulary in projections, never in objects.
Manifest 099 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b130 (commit 0a467e0, run.sh idempotent, 23/23,
check-manifest PASS).

claims: rendering-is-local-dialect, ref-vocabulary-is-free, objectified-vocabulary-is-content, the-rendering-is-unaccountable

## claim: rendering-is-local-dialect
says: One graph renders as arbitrarily many byte-distinct texts, one
per local dialect configuration, while every object digest holds. The
rendering is produced by local machinery (format strings, timezone
env, ref aliases) at read time; the store never sees it. Three viewers
cloned from one nexus, each with different log format and timezone,
produce three pairwise-distinct renderings — yet the sorted object-set
digest of each equals the nexus digest exactly.
evidence: poc-b130/run.sh probes Q1a–d — nexus is 3 commits deep with
topic at the middle commit; three dialect renderings (fuller/iso-local
under TZ=UTC, fuller/iso-local under TZ=America/New_York, custom
format under TZ=Asia/Shanghai) yield 3 distinct sha256 streams; and
dig(va)=dig(vb)=dig(vc)=D0, the nexus digest
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b130
commit: 0a467e0
rerun: bash run.sh  # Q1a–d PASS: 3 renderings 3 byte streams, one digest everywhere

## claim: ref-vocabulary-is-free
says: Addressing names are dialect. Three branch names (main, trunk,
maître) for one tip resolve to one object id; creating the renamed
refs moves zero object bytes; and the name exists only as a filename
in refs storage — ref file content is a bare graph hash, never the
name, and no object byte contains any of the dialect names. The same
holds for lightweight tags: two names for one target, digest
unchanged.
evidence: poc-b130/run.sh probes Q2a–d — rev-parse of trunk and maître
both equal the nexus main tip; digests of va and vb equal D0 after
renaming; find over .git/refs locates exactly 2 filename entries while
grep of ref-file content for the names yields 0 and grep of all object
content yields 0; lightweight tags v1 and primus resolve to the same
target with digests still D0
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b130
commit: 0a467e0
rerun: bash run.sh  # Q2a–d PASS: three names one id, digest unmoved, names live only as filenames

## claim: objectified-vocabulary-is-content
says: Dialect ends where the substrate objectifies it. An annotated
tag bakes its name into an object: two names (v1.0, release-one) for
the same commit produce two distinct tag objects whose byte difference
is exactly the name line; the digest moves — vocabulary entered the
store. And objectification is one-way until garbage collection:
deleting the tag refs leaves both named objects unreachable with the
digest still moved, and only gc --prune=now returns both stores to D0.
evidence: poc-b130/run.sh probes Q3a–d, Q5d–e — tag object ids differ
for v1.0 vs release-one; dig(ta) and dig(tb) both differ from D0 after
annotated tagging; cat-file of the tag object contains the line "tag
v1.0"; diff of the two tag objects shows exactly 2 changed lines (the
name lines); after tag -d both digests remain moved (objects persist
unreachable); after gc --prune=now both digests equal D0
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b130
commit: 0a467e0
rerun: bash run.sh  # Q3a–d PASS: name in bytes, digest moved; Q5d–e: persists until gc

## claim: the-rendering-is-unaccountable
says: No rendering carries a mark of which of its parts are graph and
which are costume. Format is free: two --format strings yield two
outputs over one digest. Addition is free: a costume string ("By:
Santa Claus") prints in the rendering beside a true hash, indistinguishable
from it, while the store contains no trace of the costume and does
contain the true author lines. Local wall-clock is free: one epoch
renders two different date strings under two timezones, while
--date=raw ignores the local timezone entirely. And omission is free:
--oneline renders no body the commit object carries. The reader of a
rendering is at the mercy of the reader's own machinery.
evidence: poc-b130/run.sh probes Q4a–d2 — cmp of two format outputs
differs with dig(vc)=D0; vc.costume contains both "Santa Claus" and
the true tip hash; object grep finds 0 "Santa Claus" and 3 "author
t <t@t>"; iso-local date strings differ between TZ=UTC and
TZ=Asia/Shanghai (with +0000/+0800 markers) while the raw renderings
are identical across those timezones; oneline output contains 0
occurrences of a body paragraph the commit object contains once
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b130
commit: 0a467e0
rerun: bash run.sh  # Q4a–d2 PASS: format/costume/timezone/omission all free of the graph
