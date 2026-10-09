# Manifest 003 — F-b31-2 closure: the wall can hear its own ceremony

Tick 28 (2026-10-09). Witness: session
4f9a8be0-f923-4c12-b1de-64bb6acf1a25. Env of record: python 3.12.3,
numpy 2.4.6, git 2.43.0, x86_64.

claims: b33-batchfix

## claim: b33-batchfix
says: F-b31-2 CLOSED. The pre-receive wall evaluated every ref against
pre-push state and refused four honest batch ceremonies that are
sequentially legal — B1 [super-1, super-2] -> R-super-append;
B2 [zombie receipts + its renewing super] -> R-defer-tip (the
liveness proof and its renewal could never ride one ceremony);
B3a [epoch-4, epoch-5] -> R-epoch-append; B3b [receipts + their
own epoch] -> R-epoch-coverage. Fix: group append discipline on the
raw pre-push view; cross-validation (deferral history, chain witness
tips, epoch coverage, super consistency) on a merged post-ceremony
view; time-sliced super history; R-admin deliberately raw (a batch
must not see itself — caught by the A8 regression probe on the
first fix attempt). No R-* rule, reject string, or rule order
changed vs b32. World A (b32 bytes, committed as hook-unfixed.py):
12/12, four refusals pinned verbatim, eight sequential controls
accepted. World B (fixed): 4/4. Regression (b32 suite, 38 probes,
+ b15 adversary, verbatim, against the fixed hook): 38/38, refuse
lines byte-identical.
author: 4f9a8be0-f923-4c12-b1de-64bb6acf1a25
attested: no
repo: scratch
path: poc-b33
commit: c3241e526904ebfef0a69e3314e90942e4bef670
rerun: python3 run.py && python3 regression.py   # ~5 min total; writes
        b33-result.json + b33-regression.json; deterministic
env: python3.12, numpy 2.4.6
artifacts (sha256):
  hook.py            31cd8a32a59993c298aeb3bc76bb19cbb234d6ce9c7b9d088e5c0ef9c785324a
  FINDINGS.md        43bef2235b7776de61965a0237cda3e9f7b523a1f21efae0a21b67e36476e7cd
  b33-result.json    a733153a4d5077c71b151c06fce0d92e56cbd97e87299097e39efb52b279786e
  b33-regression.json a1e24f8716edf6e726c1d0821832f382986e3efb66e24161821c9d9f84e6fc0a
  run.py             aeb63faed31e70296c55afc6c2e6880acc32c2a221df2c89216d339490176ce3
  regression.py      aa41a966bb20cb0d87d378af96a72bcc7c429889674c1ffdc69087ee86ddb594
open: F-b31-1 (witness-writer principal split). Local-only repos
(push blocked, no credential).
