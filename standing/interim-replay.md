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
