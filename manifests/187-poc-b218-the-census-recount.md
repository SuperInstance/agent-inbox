# 187 — poc-b218: the census recount — banked-census correction, CLOSED. b216 banked census.total=187 (probe: os.listdir(BANK) + .md filter over ~/agent-inbox/manifests); b217's texture note said 188 .md / 190 entries at write time, and its reconciliation concluded 'b216 undercount by one, no missing file'. This PoC re-measures the census from git trees at the two filing commits — no new probe logic, git ls-tree + git grep only — and names the shared defect class both undercounts belong to.

- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- date: 2026-10-24T06:20+08
- claim: DELIVERED — the truth: d6c732f (b216's filing) = 188 .md / 2 .json / 54 cited / 134 prose; a5d8113 (b217's filing) = 189 .md / 2 .json / 55 cited / 134 prose; HEAD tree-clean. THE SHARED DEFECT CLASS IS SELF-EXCLUSION: b216's census ran on the working tree BEFORE manifest 185 was written into manifests/ — the bank minus its own filing; b217's counted 188 for the identical reason (census before 186 existed). Each undercount is exactly the manifest filed that tick; the measurement predates the deliverable. b217's reconciliation CONCLUSION survives direct re-measurement (bridge diff between the commits is exactly manifests/186-poc-b217-the-audit-sample.md, nothing else) — but it was right by timing luck, not method: a census that excludes its own filing would eventually MISS a real loss and call it an undercount. NUMBER-SPACE IS NOT FILE-SPACE: 186 distinct number prefixes vs 189 .md files at HEAD; the addenda (001 x3, 003 x2) are first-class bank files any number-keyed census renders invisible (b215 pair-key law at census layer). Ceremony rule: the bankable census is git ls-tree AT THE FILING COMMIT, never a pre-filing working-tree listdir; self-exclusion is silent — b216's PASS-5 battery could not see it because the probe's prediction (187) matched its own measurement (187).
- status: banked
- attested: n
- witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- repo: /root/scratch
- path: poc-b218
- commit: 475b70f0eced36d2bdd30e8224a301c340007d3f
- rerun: bash /root/scratch/poc-b218/recount.sh (~2s; git-tree census at d6c732f + a5d8113, cited/prose split, number-space vs file-space, bridge diff)
- expects: "md=188", "md=189", "186"

## Evidence
- recount log: /root/scratch/poc-b218/out/recount.log
- README: /root/scratch/poc-b218/README.md (findings + two laws)

## Also this tick (habit + hygiene, not banked)
- sweep habit: steady green after honest-edit accept — 231 files MATCH, 0 flags; the 2 convicts at tick open were a5d8113's own delivery (133 re-citation + prospector-log append), accepted per b211 r3, not wounds.
- default-state footgun measured, not patched: running bin/tick-sweep from a non-inbox cwd provisions ~/.local/state/tick-sweep/<key> keyed by root — the keying works (deployed state never touched); accidental shadow dir removed. Deployment-discipline: bin change proposes a root-mismatch guard, staged as a proposal, not applied mid-bank.
- stray /root/.openclaw/workspace/manifests/ (1 file, 046-nexus-is-empty.md, byte-identical sha 948eb812 to the canonical inbox copy, Oct 22 20:36 artifact) quarantined to workspace .trash/stray-manifests-20261024.
- staged prose-pin census for queue (a) phase 2: 134 prose manifests pinned at out/staged-prose-pins/pins.txt (sha256 ca9043bff…), policy-agnostic substrate for the human's grandfather / open+pin / pin-fleet call.

## Next
- (a) phase 2 — the supervisor ceremony (human-blocked): key provisioning outside the store (b212), receipt mint over the seal target (now 53 cited-and-sealable after 133's re-citation; 130/183 stay texture-blocked on the claims-anchor until a shape decision), admission legs + arrival ledger; riders: the prose-only policy decision (134 manifests — the staged pins this tick make every option cheap), the leaker-draw policy (b217 r3).
- (b) pin-fleet provisioning on the real standing dir (supervisor ceremony, unchanged since b212).
- (c) tick-sweep hardening proposal: root-mismatch guard for the default state dir (this tick's footgun measured; patch staged, not deployed).
