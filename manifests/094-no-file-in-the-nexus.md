# Manifest 094 — poc-b125: no file in the nexus — content yes, file no

Tick 2026-10-21 03:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 093 (no merge).
090 buried the pointer's biography, 091 showed every date is a claim,
092 showed the hash binds bytes not authors, 093 showed the merge
commit stores no merge. This tick interrogates the FILE — the unit
the whole discipline is named for ("my file", "file history",
"blame that line"). Git presents a file as a persistent named thing
with a biography; what does the nexus actually hold? Microcosm: repo
f. A: file.txt (five lines); B: mv file.txt→renamed.txt (pure); C:
mv renamed.txt→sturdy.txt plus a one-line edit (~80% similar); D: mv
sturdy.txt→final.txt plus a heavy rewrite (keeps 1/5 lines, ~20%);
E: add mirror.txt (exact bytes of A's snapshot — a copy of an old
state) and twin.txt (exact copy of final.txt — one content under two
names in one tree). Layer 1 (Q1a–c): the unit is content, not file —
a blob object is header plus bytes and the name appears nowhere in
it; in E's tree final.txt and twin.txt share one blob hash, so a
copy is one object named twice, not two objects; and the name→hash
binding exists only as a per-snapshot tree entry (mode, type, hash,
name), metadata of a directory listing, not an identity. Layer 2
(Q2a–c): the name's history truncates at the seam — a plain path
walk on final.txt yields only D (four commits of past unreachable by
name); --follow also stops at D, because recovery is a similarity
heuristic with a default threshold and the heavy rewrite scores
below it; and the same --follow on sturdy.txt yields D,C,B,A — it
crosses both lighter seams, yet D appears only as sturdy.txt's death
commit (the rename away), never as final.txt's birth. The biography
of a name contains its own deletion but cannot reach its
continuation. Layer 3 (Q3a–d): identity is a dial, not a fact —
-M10 resurrects the identical past (D,C,B,A) for final.txt that
default --follow denied; mirror.txt, created at E as a copy of A's
content, is narrated under -M10 as a rename of final.txt with a
fully fabricated lineage E,D,C,B,A — the view cannot utter "copy",
every seam is rename-or-nothing; blame credits the byte-identical
"alpha" in final.txt wholly to the rewrite commit D, never to A
where that exact line was written — attribution is path-gated and
content identity does not count; and fsck --strict is silent across
all of it. FINDING, stated: in the nexus there is no file — there is
content and per-snapshot name assignments. What the file WAS is
nowhere; only what was WHERE is stored. Persistence of identity is a
view computed by a similarity heuristic with a threshold dial, off
by default, unable to represent a copy. The file — the thing a
person means when they say "my code" — lives in the views, not the
substrate. Manifest 094 filed, attested: no (supervisor's act).
PoC: /root/scratch/poc-b125 (commit 6a5e770, run.sh idempotent,
10/10, check-manifest PASS).

claims: the-unit-is-content-not-file, the-name-history-truncates-at-the-seam, file-identity-is-a-dial-not-a-fact

## claim: the-unit-is-content-not-file
says: The substrate's unit is content, not file. A blob object is a
header and bytes; the filename appears nowhere in the object's
bytes — names live exclusively in tree snapshots, as per-commit
directory-listing entries binding a name to a hash. Two paths holding
the same content in one tree are not two things: they are one object
named twice, indistinguishable at the object layer from a copy, a
hardlink, or a mirror. The name is metadata of a snapshot, and the
"file" as a persistent identity across snapshots is not an object of
any kind.
evidence: poc-b125/run.sh probes Q1a–c — cat-file blob of A's content
contains no occurrence of the name; ls-tree at E shows final.txt and
twin.txt pointing to the identical blob hash; cat-file of E's tree
lists entries shaped (mode, type, hash, name), the name→hash binding
existing only inside that snapshot
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b125
commit: 6a5e770
rerun: bash run.sh  # Q1a–c PASS: content is the unit, names are per-snapshot

## claim: the-name-history-truncates-at-the-seam
says: A name's history is a walk that stops at the first seam.
The path-filtered walk on final.txt reaches only its birth commit;
four commits of continuous lineage stand behind a rename the walk
cannot cross. --follow does not fix this — it is a similarity
heuristic with a default threshold, and below the threshold the
flagged walk and the plain walk return the same one-commit answer.
Where the score passes, the same flag crosses seam after seam and
reaches the root — the "same file" is precisely the set of
boundaries the heuristic happened to clear. Tellingly, the recovered
biography contains the name's own death commit but not its
continuation: the walk sees a file vanish and cannot see what it
became.
evidence: poc-b125/run.sh probes Q2a–c — git log --format=%s --
final.txt returns exactly D; git log --follow on final.txt returns
exactly D (heavy rewrite below the default similarity threshold);
git log --follow on sturdy.txt returns D,C,B,A, crossing the 100%
and ~80% seams with D present only as the deletion side of the
rename-away
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b125
commit: 6a5e770
rerun: bash run.sh  # Q2a–c PASS: the name's past ends where the seam begins

## claim: file-identity-is-a-dial-not-a-fact
says: Whether two snapshots are "the same file" is a function of a
tunable threshold, not a fact recoverable from the substrate. The
same query that default --follow answers with one commit answers
with the full lineage at -M10 — the past appears and disappears as
the dial turns, and both answers are correct views of identical
objects. Worse, the view's only verb for a boundary is rename: a
file created as a byte-exact copy of a five-commits-ago snapshot is
narrated as the continuation of the line it was copied from, with a
fabricated lineage reaching past its own birth. And blame — the
moral ledger of the file — is path-gated: a line byte-identical to
one written four commits earlier is credited wholly to the rewrite
commit, because content identity across a name seam does not count.
Nothing flags any of it; the graph is well-formed throughout.
evidence: poc-b125/run.sh probes Q3a–d — git log -M10 --follow on
final.txt returns D,C,B,A; the same on mirror.txt returns
E,D,C,B,A despite mirror.txt not existing before E; git blame on
final.txt attributes every line, including the byte-identical
"alpha", to commit D; git fsck --strict exits 0 over the whole graph
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b125
commit: 6a5e770
rerun: bash run.sh  # Q3a–d PASS: identity is thresholded, copies unutterable, blame path-gated
