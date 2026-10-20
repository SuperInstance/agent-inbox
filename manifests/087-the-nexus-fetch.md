# Manifest 087 — poc-b118: the nexus fetch — under v2 the pin is a skeleton key

Tick 2026-10-21 00:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 085 (a foreign tip
checks out by bare hash once the object is local): what PERMITS the
object to cross? The documented consent knobs (uploadpack.
allowAnySHA1InWant / allowReachableSHA1InWant / allowTipSHA1InWant) are
supposed to gate hash-addressed retrieval — "not our ref" / "Server
does not allow request for unadvertised object". Microcosm: universe b
holds a reachable commit and a dangling one (commit-tree, no ref, absent
from ls-remote); fresh universes a0..a3 fetch the dangling pin by bare
hash while sweeping protocol.version x the uploadpack flags. Layer 1
(Q1): b advertises refs only; the dangling pin is offered nowhere and
named by no ref. Layer 2 (Q2): under protocol v2 — the DEFAULT since
git 2.26 — with allowAnySHA1InWant EXPLICITLY FALSE, the bare-hash want
of the unreachable commit is honored anyway; object lands typed commit.
Layer 3 (Q3): protocol v0 forced, same flags: refused — "Server does
not allow request for unadvertised object". The gate is real, but only
on the old protocol. Layer 4 (Q4/Q5): the verdict flips on a single
server-side boolean (v0 + allowAny: crosses; v0 + reachable-only:
reachable crosses, dangling refuses) — and then, under v2 with the
weaker rung set, the dangling want sails through anyway. Layer 5 (Q6):
arrival state — the fetched object is real (cat-file -e), detached
checkout byte-identical across universes, yet no ref names it,
for-each-ref is blind, ls-remote advertises nothing: the pin is its
only handle. FINDING, stated: the consent layer for hash-addressed
retrieval is a property of the protocol VERSION, not of the documented
knobs. The uploadpack.allow* flags gate v0's refusal; v2 does not
consult them at all — any object a v2 server holds, unreachable,
unadvertised, unreferenced, can be pulled by anyone who knows the pin.
The protocol upgrade silently deleted a security boundary while
leaving the knobs in the documentation, so operators believe they are
turning a lock on a door that is already open. Same relocation thread
as 086/085/084/083/082/081/080/079: every structure git appears to
enforce natively is a property of which protocol version is speaking,
not of the substrate's object model.

Manifest 087 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b118 (commit caad5ae, run.sh idempotent, 15/15,
check-manifest PASS).

claims: v2-ignores-hashwant-gates, the-gate-is-v0-only, consent-is-one-boolean, the-pin-is-the-only-handle

## claim: v2-ignores-hashwant-gates
says: Protocol v2 (default since git 2.26) honors a bare-hash want for
any object the serving repository holds — reachable or dangling,
advertised or not — without consulting uploadpack.allowAnySHA1InWant
or any of the documented consent flags. Setting allowAnySHA1InWant
false explicitly does not prevent the retrieval.
evidence: poc-b118/run.sh probe Q2, v2 fetch of the dangling pin with
allowAnySHA1InWant=false crosses, object present typed commit in a0
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b118
commit: caad5ae
rerun: bash run.sh  # Q2 PASS: v2 + allowAny=false, dangling pin crosses anyway

## claim: the-gate-is-v0-only
says: The documented refusal — "Server does not allow request for
unadvertised object" — materializes only on protocol v0. Forcing
protocol.version=0 with default flags refuses the identical bare-hash
want that v2 honored in the same repository moments earlier. The
consent ladder (allowTip / allowReachable / allowAny) is an artifact
of the old protocol.
evidence: poc-b118/run.sh probe Q3, v0 fetch refused with "unadvertised
object", object verified absent from a1
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b118
commit: caad5ae
rerun: bash run.sh  # Q3 PASS: v0 + allowAny=false refused, unadvertised object

## claim: consent-is-one-boolean
says: Where the gate does exist (v0), retrieval policy is a single
server-side boolean, not a property of the pin or the client: the
same want, from the same universe, flips from refusal to success when
allowAnySHA1InWant becomes true. The weaker allowReachableSHA1InWant
rung admits ref-reachable hashes and refuses dangling ones — but only
under v0; under v2 the same dangling want crosses with the weaker rung
set.
evidence: poc-b118/run.sh probes Q4 and Q5, v0+allowAny crosses with
byte-identical checkout; v0+reachable admits REACH/refuses DANGL;
v2+reachable admits DANGL anyway
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b118
commit: caad5ae
rerun: bash run.sh  # Q4/Q5 PASS: one boolean flips v0; ladder is v0-only

## claim: the-pin-is-the-only-handle
says: A fetched-by-pin dangling object becomes a nexus resident with
no handle but its hash: present in the object store (cat-file -e),
byte-identical content on detached checkout, yet no ref names it,
for-each-ref is blind, and the receiving universe advertises nothing.
Addressing after retrieval is word-of-mouth: the pin must be
communicated out-of-band, since no advertisement will ever mention it.
evidence: poc-b118/run.sh probe Q6, a3 holds the object, for-each-ref
and ls-remote both blind to it
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b118
commit: caad5ae
rerun: bash run.sh  # Q6 PASS: object real, refs blind, nothing advertised
