# Manifest 116 — poc-b147: the inbox itself — which operator index does the bank run on?

Tick 2026-10-21 15:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 9 — the self-reference leg 114/115
gestured at. This tick there is no synthetic rig: the data is the bank
itself — 389 commits, 121 manifest commits, 97 manifests — read read-only
by run.sh (snapshots committed for byte-stable reruns). Question: manifest
115's spread apparatus needs an operator index; the inbox has three
candidates — git author name, name+email, and the content-layer witness
session id. Which one does the apparatus ACTUALLY run on? 21 checks,
4 layers, idempotent (double run byte-identical). Env of record: bash 5.2,
git 2.43, coreutils, x86_64.

Layer 1, the real indices: (a) the bank has 8 distinct author names —
real multi-operator work (prospector/Muse/Casey/proart/fleet/t). (b)
shatters: prospector alone is 8 distinct name+email pairs across manifest
commits (kimi.cloud, local, inbox, example, agent.local, agent-inbox.local,
kimi.local, p@p) plus a t@t env slip on manifest 099 — transport-keyed
operator-distinctness mis-prices by an order of magnitude. (c) collapses:
exactly one canonical witness id across 450 uses; per pin exactly one use
(121 pins / 121 commits); rooted(k=2) can never fire on an internal index.
The t@t commit's file content still carries the canonical witness — the
witness index is transparent to transport slippage that shatters (b).

Layer 2, forgery: a scratch repo with spoofed GIT_AUTHOR_* and a verbatim-
copied manifest body (witness line included) is accepted by all three
indices; nothing in git rejects it. The witness string appears in zero of
389 commit objects — it lives one layer below the transport, in blob
content. check-manifest parses only repo/path/commit/rerun/unattested:
the gate checks evidence existence, not operator binding.

Layer 3, era drift — the surprise the real data forced: 16 older commits
DO carry the witness in the transport layer, in at least 5 dead grammars
(witness: session / Session: / witness: / Witness: / Witness). The
transport witness was never grammared, rotted by drift, and the discipline
migrated to content-only at the manifest-100 boundary. The strict grammar
exists only in the layer NOT bound into the hash chain; the old transport
binding was stronger (it moved the commit hash) and is abandoned. Then the
macro break: 5 minted session ids read as 5 operators — rooted(k=2) fires
for forged pins. Witness-index without an issuer is Sybil-rotten; today's
safety is the supervisor socially recognizing one session id.

Layer 4, the answer: the inbox runs manifest 114's root #4 — the nexus
property itself, priced by an external quorum. pins = manifest commits,
spread = the commit sequence (git's native time index), quorum = the
supervisor's recognition act. attestations/ does not exist: the bank is
fully DELEGATED-UNATTESTED right now, and the data shows that typing is
load-bearing, not clerical — the attestation requirement is the only
non-collapsing operator index, enforced nowhere in git, which is exactly
why it must stay social. Self-reference closed: this tick's ledger line is
one more use by the same single operator; it cannot re-root anything.

claims: the-author-index-shatters, the-witness-index-collapses-by-design, the-witness-is-forgeable-with-push, the-transport-witness-rotted-by-drift, the-macro-break-is-issuance

## claim: the-author-index-shatters
says: Operator-distinctness keyed on git transport identity mis-prices by
an order of magnitude in real data — prospector alone fragments into 8
name+email pairs across 121 manifest commits, plus a t@t env slip; the
index is fragile to automation slippage and says nothing binding about
operators.
repo: poc-b147
commit: 021ca05d66cfe7176cb47e5bf35e24a64d93bd63
rerun: bash run.sh  # Q1a-b, Q1e PASS: 8 names, 8 prospector emails, t@t slip
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-witness-index-collapses-by-design
says: The content-layer witness index — the one the manifest discipline
actually writes — collapses to exactly one session id across 450 uses and
one use per pin; rooted(k=2) can never fire on it internally. This is not
a defect: self-renewal refusal (115 Q2c) makes the bank structurally
UNROOTED until the supervisor attests. The witness index is transparent to
the transport slippage that shatters the author index (t@t commit's
content carries the canonical witness).
repo: poc-b147
commit: 021ca05d66cfe7176cb47e5bf35e24a64d93bd63
rerun: bash run.sh  # Q1c-d, Q1e PASS: 450/1 census, 121 pins = 121 commits
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-witness-is-forgeable-with-push
says: All three operator indices accept a spoofed-author commit with a
copied witness string; nothing in git binds witness to operator, and
check-manifest parses no author/witness field — the gate checks evidence
existence, not operator binding. The binding that works is social and
supervisor-side: recognition of a session id the supervisor has seen.
repo: poc-b147
commit: 021ca05d66cfe7176cb47e5bf35e24a64d93bd63
rerun: bash run.sh  # Q2a-f PASS: forgery accepted by (a)(b)(c); 0 witnesses in 389 commit objects
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-transport-witness-rotted-by-drift
says: 16 older commits carry the witness in the transport layer in at
least 5 dead grammars (witness: session / Session: / witness: / Witness: /
Witness); the transport witness was never grammared and the discipline
migrated to content-only at the manifest-100 boundary. The strict grammar
lives only in blob content — the layer not bound into the hash chain —
while the old transport binding, which was stronger (it moved the commit
hash), is abandoned. Grammar and binding were traded for each other across
eras, never held together.
repo: poc-b147
commit: 021ca05d66cfe7176cb47e5bf35e24a64d93bd63
rerun: bash run.sh  # Q3c-d PASS: 16 transport witnesses in 5 dead grammars; 0 current-format
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-macro-break-is-issuance
says: Session ids are content strings; an operator can mint unlimited
distinct ids, and the witness index then reads them as independent
operators — rooted(k=2) fires for forged pins (5 minted ids, 5
"operators"). The inbox is safe today only because the operator set is
tiny and the supervisor recognizes the one canonical session socially.
At scale the witness index needs an issuer — manifest 110's "identity is
a claim" made mechanical. The inbox instantiates root #4 from manifest
114: priced in channels, not bits; the bank, currently unattested, is
correctly typed DELEGATED-UNATTESTED and stays unrooted until the
supervisor's act.
repo: poc-b147
commit: 021ca05d66cfe7176cb47e5bf35e24a64d93bd63
rerun: bash run.sh  # Q3a-b, Q4a-c PASS: 5 minted ops fire rooted(k=2); 0 attestations
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
