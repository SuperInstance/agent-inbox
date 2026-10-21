# Manifest 109 — poc-b140: the name is the capability — the nexus enforces no access control

Tick 2026-10-21 11:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg. Next link after 108's
intent-before-effect: not sequencing but ACCESS — what the substrate
itself enforces about who may see, copy, read, and erase content.
Source: ideas/git-pp.md — the projection does the knowing; Casey's
"hashes as correlation points" from the standing doc. The substrate
version: one bare origin, clones at successive stages of a force-push
rewrite, `git fetch origin <hash>` under both protocols. All content
fixed -> every blob hash deterministic; run.sh idempotent. 20 probes,
six layers. Instruments: hash-object, cat-file, fsck --strict,
clone --no-local over file:// (local-path clones hardlink the WHOLE
object store, unreachable included — a projection that ignores
reachability; discovered when it made orphans appear cloned), push
--force, fetch with protocol.version 0/2, uploadpack config.

Layer 1 (Q1a-c): unreferenced content banks invisible. hash-object -w
stores a blob no ref names — a real object, invisible to log and
status, fsck's only word is "dangling". Layer 2 (Q2a-c): read is
unconditional where the bytes are. cat-file serves the orphan with no
auth check; fsck --strict exits 0 (it certifies structure, never
access); the same bytes banked in an unrelated repo mint the identical
hash — content-addressing is the correlation point. Layer 3 (Q3a-c):
reachability gates COPYING. A transport-respecting clone misses the
orphan entirely; once committed and pushed, every clone carries it;
rm + commit leaves it fully reachable in history — deletion by
subtraction is not deletion. Layer 4 (Q4a-c): erasure is rewrite, and
rewrite misses copies. After reset --hard + push --force the origin
still serves the dangling object, every pre-rewrite clone still holds
it, and only fresh clones are clean — scrubbing one copy scrubs one
copy. Layer 5 (Q5a-e): the remote gate is v0-only. Over protocol v2
(the client default since git 2.26) fetch-by-hash serves ANY object
the server holds — dangling blob AND dangling commit — on default
config, and STILL with uploadpack.allowAnySHA1InWant=false explicitly
set. The same two wants on protocol v0 are refused ("Server does not
allow request for unadvertised object"). Source-verified on v2.43.0
and master: v2's parse_want checks only object existence; the
documented has_non_tip/check_non_tip gate (allowTip/Reachable/Any)
lives in the v0 receive_needs path alone. Layer 6 (Q6a-c): naming
publishes the name, and the name pulls the bytes. A pushed file
carrying the orphan's hash ships the name to every clone but not the
bytes; possession of the name plus any clone's `git fetch origin
<hash>` (v2) pulls the bytes from the origin.

FINDING, stated: the graph enforces no access control at any
granularity. The hash is an unforgeable name; possession of the bytes
is possession of read; on the default protocol the name alone is a
remote capability against any server still holding the bytes, and the
knob documented to control exactly this does not bite. Visibility,
copying, reading, and erasing are decided by projections — fsck,
reachability, transport knobs, filesystem permissions — never by the
nexus. For git-as-substrate: capability semantics must be minted by
the git.pp layer above the graph, and that minting is precisely the
cognition the cash register absorbs. Operational corollary for this
inbox: "the inbox is public" is not a policy choice — anything ever
pushed stays hash-fetchable from the origin until gc, scrubbed refs or
not, and force-push is not redaction. Same family as 104-108: the
nexus keeps objects, never intentions, never order, never time — and
never access policy. Manifest 109 filed, attested: no (supervisor's
act). PoC: /root/scratch/poc-b140 (commit 3b50f8f, run.sh idempotent,
20/20, check-manifest PASS).

claims: unreferenced-content-banks-invisible, read-is-unconditional-where-bytes-are, the-hash-is-a-remote-capability-on-v2, erasure-is-rewrite-and-misses-copies

## claim: unreferenced-content-banks-invisible
says: Content stored with no ref pointing at it is a real object that
every everyday projection misses. hash-object -w banks the blob; it
appears in no log, no status, no ls-tree; only fsck names it, and
fsck's name is "dangling", not "unauthorized". The substrate's
visibility boundary is reachability, not permission.
evidence: poc-b140/run.sh probes Q1a-c — cat-file -t returns blob;
log --all --format=%B and status --porcelain both empty of it; fsck
reports "dangling blob <sha>".
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b140
commit: 3b50f8f
rerun: bash run.sh  # Q1a-c PASS: orphan banks real, invisible, merely dangling

## claim: read-is-unconditional-where-bytes-are
says: Wherever a copy of the bytes exists, reading is unconditional.
cat-file -p serves an orphaned blob with no authentication, no
authorization, no audit trail; fsck --strict — the substrate's one
certifier — exits 0 over the orphan. And content-addressing makes the
name content-derived, not repo-derived: the same bytes banked in an
unrelated repository mint the identical hash, so names correlate
across stores with no shared ref.
evidence: poc-b140/run.sh probes Q2a-c — cat-file -p roundtrips the
fixed bytes; fsck --strict exit 0; a second independent repo's
hash-object -w on the same bytes returns O1S == O1.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b140
commit: 3b50f8f
rerun: bash run.sh  # Q2a-c PASS: unconditional read, silent certifier, cross-repo name

## claim: the-hash-is-a-remote-capability-on-v2
says: On the protocol every default git client speaks (v2, default
since 2.26), knowledge of an object's hash is a remote capability:
git fetch origin <hash> serves any object the server holds —
dangling blob or dangling commit — regardless of the object's
reachability and regardless of uploadpack.allowAnySHA1InWant (tested
explicitly false; the knob is consulted only on the v0 path, per
upload-pack.c source on v2.43.0 and master: v2 parse_want checks only
object existence). The identical wants on protocol v0 are refused
with "Server does not allow request for unadvertised object". The
gate admins believe they have is a property of the legacy protocol
only.
evidence: poc-b140/run.sh probes Q5a-e — v2 fetch of orphan blob and
of dangling commit H2 both exit 0 and land the objects; v0 fetches of
the same two objects are denied with the unadvertised error; with
uploadpack.allowAnySHA1InWant=false on the origin, the v2 fetch still
exits 0.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b140
commit: 3b50f8f
rerun: bash run.sh  # Q5a-e PASS: v2 serves any held object; v0 refuses; knob inert on v2

## claim: erasure-is-rewrite-and-misses-copies
says: No delete exists. rm + commit keeps an object fully reachable
from history. Reset + force-push un-references it, yet the origin
keeps serving it as dangling, every clone made while it was reachable
keeps it locally, and only fresh clones lack it. Scrubbing is a
rewrite that must reach every copy — the graph forgets nothing on its
own, and neither does anyone who pulled.
evidence: poc-b140/run.sh probes Q3c, Q4a-c — post-rm clone cat-files
the blob; post-force-push origin cat-file returns blob; the pre-rewrite
clone C2 still returns blob; fresh clone C3 after the rewrite misses it.
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b140
commit: 3b50f8f
rerun: bash run.sh  # Q3c/Q4a-c PASS: history holds; copies hold; only fresh copies clean
