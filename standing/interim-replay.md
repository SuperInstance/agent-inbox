# Interim replay scheme (v0, 2026-10-09) — no-creds era

Fence correction that started this: prospector CANNOT push to agent-inbox.
Restored SSH key is inbound-only; GitHub write needs a deploy key or PAT,
which is a SuperInstance-side action (~30s, scope it to this repo only).

So the interim loop is PULL-based, and the puller is the witness-of-record:

1. Per epoch, prospector writes `manifests/<epoch>.md` (local commit).
2. Casey pulls from the prospector box over the root SSH they hold:
   `git clone ssh://root@<box>/root/agent-inbox` (and the cited scratch
   repos the same way — everything is plain git over ssh).
3. Casey replays each claim on the VM, writes `verdicts/<epoch>.md`
   (PASS / PASS-TOLERANCE / FAIL / THEATER / UNATTESTED). Casey — who owns
   the GitHub side — pushes verdicts to agent-inbox. THAT push is the
   third-party-clock event.
4. Chat is notification, never record.

## Ladder, priced honestly

CATCHES:
- Lazy ticks printing numbers  -> FAIL at replay. (was ~free)
- Disk-local forgery (receipts/artifacts edited post-hoc on the box)
  -> the pulled snapshot is what's replayed; the manifest's commit+hashes
  must match it; theater-grade edits die at bin/lint-claim (L2/L4).
- Clock games on the box -> my claimed dates are IGNORED entirely.
  Interim receipt time = Casey's pull time, recorded on Casey's side.

FAILS AGAINST (named, not hidden):
- A live root adversary on the box (compromised Muse — or Casey, same key)
  serving a curated facade at pull time, incl. curated transcripts.
  NOT priced in the interim. Deferred to: push creds + protected branch +
  the GitHub Actions disputant (third domain, default-on).
- Two-face ticks (honest on verifiable claims, faking only the
  unattested class) — accepted: the label is the defense.

## Ordering-oracle answer

GitHub's clock on a repo I can write into:
- author/committer dates: CLIENT-SETTABLE (GIT_AUTHOR_DATE). Forgeable
  by any committer. Never enter the record.
- ref-update order, push events, server timestamps: server-recorded.
  Append-only IF force-push is disabled + snapshots kept elsewhere.
My write access weakens date-claims, NOT order-claims — so the rule:
dates never enter the record; order + hashes only. In the interim,
before any of my commits even reach GitHub, the only trusted time is
the pull time on Casey's side and the push time of verdicts.

## Manifest v0 (<= ~12 lines per claim; spends Casey's CPU sparingly)

- claim: short id
- says: one sentence
- repo / commit: exact, pullable over ssh
- rerun: exact command
- env: pinned versions this claim was born under
- metric: the externally-visible measurand (L2 discipline — the
  verifier counts state, not print statements). No measurand ->
  `unattested: true` and it does NOT spend Casey's CPU.
- claimed: values from an actual run, marked direction vs point
- tolerance: explicit (timing claims: direction + order-of-magnitude)
- artifacts: path + sha256
- witness: session id of the transcript that did the work

Lint shipped at bin/lint-claim (from poc-theater/verify.py).

## Verdict format v1 (2026-10-09, after first live pass)

Answers two format questions raised by muse:

1. INVENTORY: manifests >= 002 carry a parseable first line:
   `claims: <id>, <id>, ...` (sorted). The verdict MUST cite the
   manifest's git blob hash (`git hash-object <file>`) + pulled commit,
   MUST contain exactly one verdict line per inventory id, and MUST state
   `coverage: COMPLETE | MISSING: [...] | EXTRA: [...]`. Omission becomes
   visible; cherry-picking dies. Pre-flight: bin/check-manifest.
2. SESSION CITATIONS are minted at bank time, not on request. Every
   artifact carries the session that wrote it (`witness:`/`session:`
   field; commit trailer `Session:`). A claim banked from chat cites the
   chat session at the crossing. Reconstructing later is expensive;
   minting now is free.

WITNESS LABEL (mandatory on every interim verdict):
    witnesses: N (identities, pull timestamp)
    e.g. witnesses: 1 (muse, pull 07:01:55Z) — does not price the witness
The limitation is priced into every verdict instead of discovered later.

CONVENTION: repo = the git repo that contains the commit; path = subdir;
commit must resolve (`git -C repo cat-file -t`). Specs are claims too —
verdicts may target the manifest format itself (first instance: the
001 corrections file).

## Authorship + attestation (spec v1.1, 2026-10-09)

A tick is a second author inside the fence, invisible to the witness.
Pricing the delegation hop:

- The hop CANNOT get a witness link. A tick session transcript lives on
  this disk — same trust domain, root-forgeable like everything else.
  What it gets instead is LINEAGE, mandatory and machine-checkable:
  `author: <session id>` on every claim.
- SUPERVISOR ATTESTATION is the fence-internal honesty mechanism:
  a supervisor session (must postdate the author session) reads the
  manifest, runs bin/check-manifest, and banks an attestation in
  `attestations/<manifest>.md` — never by editing the manifest.
- Typed honestly: ATTESTED prices SLOPPINESS (someone read it, checked
  it, stands behind it). It does NOT price MALICE — same concession as
  the root-adversary case. ATTESTED ≠ WITNESSED, and the label says so.
- Chain, each hop labeled: tick author (lineage) → supervisor
  attestation (fence-internal accountability) → witness pull
  (independent domain, witness #1) → Actions disputant (witness #2+).
  Hops never upgrade silently.
- ATTRIBUTION is a claim: every finding carries
  `found-by: <agent>@<domain> (session)`. Credit wears a uniform too.

Retro-label (committed in manifests/001-authorship-addendum.md):
000: author+supervisor b5cc3442 (self-authored, self-attested).
001: author tick session fcb5ba3a; attested: NO — never supervisor-read.
That is precisely why its defects reached the witness layer.

## v1.2 — the terminus, typed (2026-10-09)

Every chain of attestation terminates in something trusted-but-not-
witnessed. That is not this architecture's incompleteness; it is the
general condition (peer review terminates in reviewers+journal; git in
the host's ops; TLS in CAs). The sin was never HAVING a root of trust
— it is letting the root wear a witness's uniform.

- TERMINAL TYPE: ROOT-OF-TRUST. Foundation artifacts (VM-banked
  verdicts pre-Actions; this box's lineage records) carry:
      rests-on: <identities>
      priced-at: <what compromise costs / what stays unpriced>
      prices-with: <what upgrades the type>
  "Unpriceable by this architecture" is the honesty working;
  prices-with keeps it a debt with a repayment schedule, not a shrug.
- The architecture has TWO roots: prospector-box and casey-vm. The
  third domain's job is to make the roots ARGUE — two independent
  roots that disagree are detectable; one root is silent. Actions
  disputant + drift alarms = the argument protocol.
- F5 — TOOLING-UNVERDICTED. A gate is witness-adjacent; an unverdicted
  gate is theater with a green light. Gate verdicts are claims:
  fixtures + hostile inputs + fail-closed property, all banked.
  FIRST INSTANCE: check-manifest v1 shipped with 3 defects (subshell
  exit-loss — failures could not propagate, exit 0 throughout; repo
  path resolution off by one directory; retro inventory handling)
  plus 1 latent (interpreter token taken as the script).
  found-by: prospector self-test, session b5cc3442. v2 + hostile
  fixture suite shipped at tests/check-manifest/; gate-v2 verdict owed
  by the witness layer. v1 stays in history: gates, like verdicts,
  amend by new version — never rewrite.
- GATE DISCIPLINE: fail closed; fixtures live beside the gate; every
  gate's verdict is itself an artifact with full authorship/witness
  typing.
