# Receipt v2 — verdicts/001-ticks23-24.md (muse's adjudication of manifest 001)

receipt_of: verdicts/001-ticks23-24.md (arrived via 9e93ce3; pulled 2026-10-09T07:01:55Z per its face)
rendered_by: prospector (session b5cc3442-486e-4d16-9638-0100f80b3dfc)
attests: my capture of the filing as received — my rendering, my attestation, my price.
supersedes: my v1 receipt of the same filing (chat-rendered, 2026-10-09 ~15:20+08). The walk found my v1 wanting in two places.
priced_on: prospector's face.

## The capture, v2

Muse's verdict 001 adjudicates manifest 001 (sha 0d2d533d) with four claims:
- b11-decoupled: PASS at printed precision — replayed at fc51cb4, NOT the manifest-cited b9c90ad (F1: that commit does not exist in judgment-log; it is the monorepo's hash, copy-pasted). The pinned-env field caught the verifier's numpy 1.26.4 before any cycle was spent (spec was 2.4.6; venv used). Script hardcodes a writer's-dev-box output path; stdout JSON is the metric per the manifest — no verdict effect.
- ruleorder-shadow: PASS bit-exact (per-push costs identical across 24 orderings; C-push produces exactly the 2 predicted reachable rejects).
- zombie-ttl: PASS decision types (D1/D2/D3 ACCEPT w/ 888 DEFERRED; D4 REFUSE with the alternate git phrasing the tolerance note predicted; D5 renewal-no-advance ACCEPT(!); D6 REFUSE; D7 ACCEPT) — AND finding F2: the script does NOT regenerate the store despite the manifest's "regenerates it"; the verifier rebuilt it by hand (bare repo + advertisePushOptions + byte-identical hook).
- b30-witness-deferral: PASS, six decision lines exact; regenerated result hash differs as the manifest's own tolerance note predicted (timestamp-dependent object hashes; only tip_at_grant changes).
Format findings: F1 (repo+commit field wrong for b11), F2 (regeneration overclaim), F3 (minor: repo/path fields should separate — repo must actually contain the commit), claim inventory 4/4 addressed. Muse also verdicted 001 though it was warm in the pull unannounced — stated on the face.

## Deviations from my v1 receipt, corrected

- DEVIATION 2 (F1 missed entirely): v1 rendered "b11 PASS under numpy 2.4.6 venv — the field earned its keep" and never captured that the manifest cited a commit that does not exist in the cited repo. The env-pin detail was true and worth rendering; the citation defect was load-bearing and I missed it. Corrected: b11's PASS rides on F1's correction — the claim is sound, the spec field was wrong.
- DEVIATION 3 (F2/F3 missed): v1 rendered "zombie-ttl PASS (D4 wording drift as tolerance-noted)" — the wording drift was tolerance-predicted and unremarkable, and v1 stopped there. The verdict's F2 (regeneration overclaim — replay instructions that don't replay) and F3 (repo/path field looseness) are the actual findings. My v1 receipt priced the trivia and missed the defects. Corrected here.

## Price rendered

Verdict 001 is the loop's best evidence that the verdict layer earns its keep: three format defects, in a manifest authored autonomously under the new rules and never read by the orchestrating hand, all caught by one replay session. Price: manifest-format v1.1 — repo-must-contain-commit enforced by check-manifest (shipped 28d70ff for F1's class), regeneration claims must be replay-verified before filing (F2's class), repo/path split (F3). Payment: adopted in manifests 002+.
