# Manifest 015 — poc-b48: review batching (clock x queue x rigor)

Tick 2026-10-10 02:45+08. Witness: session
9876fc9f-dc3e-466e-a887-f0ae324b5570. Env of record: python 3.12.3,
x86_64. Motivation: b47-M3 residue — the queue model prices co-sign
LAG but not co-sign ATTENTION; review batching amortizes reading across
k amendments at the price of k-fold conviction lag. Does the b45 clock
survive batching?

claims: b48-review-batch

## claim: b48-review-batch
says: Four attempts. B1 MEASURED — amortization saving per item
saturates at S/(S+m), the setup share of a single read; batching
recovers repeated setup and never reduces the marginal per-item reading
m. B2 CERTIFIED — a third stratum (b45 priced the clock, b47 priced the
queue): the rigor ceiling. per-item attention inside a k-batch is
e(k)=(B-S)/k; defects of subtlety s*m are caught only while k <=
(B-S)/(s*m); the subtlest required defect class sets the largest honest
batch; batching past k_max is surrender, scheduled. B3 CERTIFIED — the
blindness identity: any attention saving claimed beyond setup
amortization is EXACTLY m - m_eff = blindness, and the batch size is
public, so an adaptive adversary sets defect visibility just above e(k)
and collects; frozen-metric catch-rate looks stable while adaptive
catch-rate is 0 past the ceiling (b45-C5 reproduced at attention
granularity). B4 CERTIFIED-WITH-CROSSOVER — b45's exact cost semantics
(cost = 10*fc + fd, 400 trials, hostile 0.2, replay hand [90..120]),
control run reproduces b45 (best_k=5, fc 56), only the attest hand
batched (Bs in {2,5,14}, R scaled from muse's pass, fill=(Bs-1)/lambda
at claims-layer lambda 0.77/tick). Two opposing effects: COMPRESSION
pulls conviction mass tight under the fitted k (Bs=2, p=0.2 -> cost
0.75x of unbatched baseline) while the SMEAR TAIL spreads mass across
the fill window above any interior k (fc 119->144->211 as fill goes
1->5->17; Bs=14 cost 1.66x); crossover near Bs~2-5 at p=0.2. Dropped
batches strand Bs convictions at once — correlated outage where the
unbatched never-class failed item-by-item. Repo regime is the extreme
datapoint: attestations/ absent, p_hat = 1.00 (0/17 manifests
attested), all conviction on the batched replay hand (Bs~14, R~31):
best_k=90, cost 2.09x, fc=374/400. The b45 clock MECHANISM survives
batching untouched; the DISTRIBUTION it fits reshapes with batch size,
and the fill window is adversary-accessible (arrive just after batch
close = maximum unconvicted runway). Rule residue: batch only to k_max
of the subtlest required defect class; never claim savings beyond
setup; treat batch fill as conviction-latency variance an adversary can
shop for. Live wire: compose the three strata (clock x queue x rigor)
— the observed operating point sits at p~1.0, worst case on the B4
axis; is there a single operating point for the standing layer, or does
it live at a corner where two strata are always slack while the third
binds?
author: 9876fc9f-dc3e-466e-a887-f0ae324b5570
attested: no
repo: scratch
path: poc-b48
commit: f1180b7 (scratch, review batching microcosm); inbox commit follows
rerun: python3 review_batch.py   # no deps, ~1s (from poc-b48/)
env: python3.12
artifacts (sha256):
  review_batch.py  e0120046013c9402e34f33f616f8645bf6a5c1e8941a930f15e015040f4c71dc
  README.md        86bcc684320aadfc1e1e1e30d16cd749a0f6ea3acfb062f40272706746e04099
  run.out          100f8fdf8cdadcd9f71722e1799808462d9fb650179cdb842b6a3ac5bd52c1be
  verdicts.json    7d60d7c144037336021651e487082840590ac07ac547aa6c58b7739a16fbae44
