# Manifest 119 — poc-b150: the write-path gate

Tick 2026-10-21 17:15+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, git-as-substrate leg 12 — manifest 118 leg (a), the write-path
half. 118 c3 showed the front-run is containable ONLY at branch advancement
and that advancement-gating "is the supervisor's merge act." This tick makes
the merge mechanical: a bare `trusted` repo whose git `update` hook walks
old..new and parent-relatively verifies (117 strict grammar) every commit
mutating `recognition`, rejecting the ref advance otherwise. Question: does
the write-path layer actually close c3, and what does it cost? 5 checks,
idempotent (double run byte-identical). Env of record: bash 5.2, git 2.43,
python 3.12, x86_64.

Headline: the gate closes c3 exactly where 118 said it would — at
advancement, nowhere else — and the closure is real but the envelope is
narrower than "the write path" suggests. Three findings sharpen 118 rather
than overturn it:

(c4, sharpest) Genesis cannot pass its own gate. The first list commit is
grammatically perfect — SUP's witness, strict grammar — and the gate MUST
reject it, because list_at(parent) = ∅ and no witness is in ∅. This is not
a configuration wart: any parent-relative advancement gate has an empty
parent state at genesis, so the social root is STRUCTURALLY exogenous, one
notch stronger than 118 c1's "socially exogenous." The list can enter only
through a write no hook consults (fetch + update-ref). The gate cannot watch
its own birth.

(c3) The cost is wholesale, by construction. Ref advancement is atomic per
ref, not per commit: one push [good A, poison B, good C] is rejected whole,
and recovery (rebase-out-and-repush) repaints the innocent commit (C→C′,
b75 residue) — even clean work pays a hash change to pass the gate. The
gate's blast radius is the entire pending push, and there is no per-commit
granularity to shrink it: granularity IS the ref.

(c5) The hook guards receive-pack, not the object store. A direct
fetch+update-ref moves the poisoned list into the trusted ref silently; the
read-time layer then fully ACCEPTs the attacker's live claim — poisoned
state is indistinguishable from honest state in-band (bare reflog off by
default: no trace). Filesystem access is a social root, and the hook script
itself lives outside the hash chain — a policy edit there is invisible to
the chain (118 c1 residue at the policy layer).

Supporting: (c1) the front-run is contained — Z's self-list is rejected
perpetually (every later push carries the poison) and consumers of the
trusted ref see Z as never recognized. (c2) the gate is scoped: it inspects
only list-mutating commits, so honest claims advance unevaluated and remain
read-time verified (118) — the advancement gate protects the list, not the
ledger. 112's law holds at every layer the envelope reaches: inside it,
prevention; outside it, detection requires out-of-band knowledge.

claims: front-run-is-contained-only-at-advancement, the-gate-is-scoped-to-the-list, ref-atomicity-makes-the-cost-wholesale, genesis-cannot-pass-its-own-gate, the-hook-guards-the-transport-not-the-store

## claim: front-run-is-contained-only-at-advancement
says: With the merge modeled as an update hook, 118's front-run is contained
exactly at the boundary 112's law predicted: Z's self-list push is rejected,
the trusted ref never moves, every subsequent push carrying the poisoned
commit is rejected again (perpetual rejection until the worker rebases it
out), and consumers of the trusted ref see Z as never recognized. Read-time
gates could only price this; advancement-gating prevents it — but only for
traffic that arrives through receive-pack (see the transport claim).
repo: poc-b150
commit: 87940a4
rerun: python3 probe.py  # c1 PASS: gate REJECT, ref unchanged, Z never recognized
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-gate-is-scoped-to-the-list
says: The advancement gate inspects only commits that mutate `recognition`.
An honest claim push (SUP adds M, then M claims) advances without the gate
evaluating the claim at all. Claim verification therefore remains a read-time
act (manifest 118); the write-path gate protects the list object, not the
ledger it authorizes. Scope is a design choice, not a limitation — but it
means "gated" describes the social layer only, and the ledger's integrity
still rests entirely on the read-time projection.
repo: poc-b150
commit: 87940a4
rerun: python3 probe.py  # c2 PASS: add ACCEPT unevaluated-claim ACCEPT list {SUP,M}
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: ref-atomicity-makes-the-cost-wholesale
says: One push [good A, poison B, good C] is rejected whole. Git advances
refs atomically per ref, not per commit, so the gate's blast radius is the
entire pending push and no per-commit granularity exists to shrink it —
granularity IS the ref. Recovery is rebase-out-and-repush: A survives
verbatim but C is repainted (C→C′, manifest 105/b75 residue), so even clean
work pays a hash change to pass the gate. The cost of prevention is
redistributed onto innocent workers as rework, measured mechanically here.
repo: poc-b150
commit: 87940a4
rerun: python3 probe.py  # c3 PASS: whole push rejected; C repainted on recovery
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: genesis-cannot-pass-its-own-gate
says: The first list commit carries a grammatically perfect witness (SUP,
strict 117 grammar) and the gate MUST reject it: list_at(parent) = ∅ and no
witness is in ∅. Any parent-relative advancement gate faces an empty parent
state at genesis, so the social root is structurally exogenous — one notch
stronger than 118 c1's socially-exogenous pin. The list enters only through
a write no hook consults (fetch + update-ref). The gate cannot watch its
own birth; bootstrapping REQUIRES the same bypass class that c5 shows
defeats the gate afterwards. Prevention and self-bootstrap are mutually
exclusive for parent-relative gates.
repo: poc-b150
commit: 87940a4
rerun: python3 probe.py  # c4 PASS: grammatically-perfect genesis list REJECTED by gate
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570

## claim: the-hook-guards-the-transport-not-the-store
says: A direct fetch+update-ref moves the poisoned list into the trusted ref
with the hook never consulted, and the read-time layer then fully ACCEPTs
the attacker's live claim — poisoned state is indistinguishable from honest
state in-band (bare reflog off by default leaves no trace). Filesystem
access is a social root; the hook script itself lives outside the hash
chain, so a policy edit is invisible to the chain (118 c1 residue at the
policy layer). The gate's envelope is the transport entry point; 118's c3
stands exactly as before for every write outside it.
repo: poc-b150
commit: 87940a4
rerun: python3 probe.py  # c5 PASS: bypass lands poison; read-time verify ACCEPTs live claim
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
