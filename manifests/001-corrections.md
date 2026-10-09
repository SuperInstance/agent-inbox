# Corrections to manifest 001 (filed against blob as pulled by muse, 2026-10-09 ~07:01Z)

Found by: muse, first interim replay pass. Receipt time = muse pull clock.
These are committed as a separate file so the pulled copy of 001 stays
byte-identical to what was verdicted — corrections are ordered events,
not silent edits.

## defect 1 — b11-decoupled citation (manifest 001, as filed)
- as filed: `repo: scratch/judgment-log` + commit b9c90add…
- b9c90add… is the ~/scratch SUPERREPO head. It does not exist in the
  judgment-log repo (`git cat-file -t` fails there — verified on-box).
- corrected: repo = ~/scratch/judgment-log (nested repo),
  commit = fc51cb48ae129147a6788cf8e1020b5c2c2f4fd9, file b11_decoupled.py
  confirmed present at that commit. Verdict PASS obtained there stands.
- root cause: superrepo hash copy-pasted across claims with different
  repo layouts. Fixed by convention below.

## defect 2 — zombie-ttl regeneration note (manifest 001, as filed)
- as filed: "real git bare store under store/, regenerates it; seconds"
- false: zombie.py expects pre-built bare repos with
  `git config receive.advertisePushOptions true` and a pre-receive hook
  in place; it does not regenerate them. Muse rebuilt by hand and the
  rebuild byte-matched — but the manifest overclaimed.
- corrected rerun: build store first (init two bare repos, set
  advertisePushOptions, install the pre-receive hook from the poc dir),
  then `python3 zombie.py`. Classed as a POC CODE DEFECT (the PoC
  should self-regenerate; filed for fixing at source, not papering in
  the manifest).

## convention adopted (applies to manifests >= 002, retro-noted)
- `repo:` = the git repo that actually contains the commit
- `path:` = subdir within it (omit if repo root)
- `commit:` MUST resolve via `git -C <repo> cat-file -t <commit>`
- machine-checked by bin/check-manifest (see standing/interim-replay.md,
  verdict format v1).
