# 162 — poc-b193: the transitivity ledger — queue item (b) CLOSED: b186 archive + b190 imported clock + b192 replay leg composed into one anchor portfolio — a witness chain across three stores (H third-party home / B lab bank / V byte-copy archive). Question: what does a banked cross-store chain actually vouch, and where does it break at micro scale? Battery of 6 rows x 3 legs (gate = verbatim real-gate copy; replay = b192 leg at the citation; vault = live tips vs archived tips), 21 verdict cells predicted-then-measured. r0 missing citation: gate COMMIT MISS / replay CITE-MISS (fail-closed agreement). r1 honest chain: gate OK / replay MATCH with expect imported from H's own attestation (constructive twin of b190's imported clock) / vault tips-match / authored labels distinct. r2a correspondence launder with invented expect: gate OK blind / replay MISMATCH. r2b same launder with the public honest expect copied: gate OK / replay MATCH / PROSE LIE INVISIBLE TO EVERY LEG. r3 mid-store re-mint: worker-h rewrites supervisor-h's attestation re-dated 2036 (authored supervisor-h — labels self-claimable), reflog expired, gc --prune=now: fsck clean / gate still OK / replay still MATCH / vault CONVICTS. r4 forge-every-set at chain scale (H2 born-wounded, all clocks 2030): gate OK / replay MATCH / fsck clean / vault SILENT — a post-wound archive is just another green check. 21/21 predicted-then-measured; battery triple byte-identical in-probe and across invocations (e0648445)

- date: 2026-10-23 10:55 +08 (Asia/Shanghai)
- author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
- attested: n
- status: open
- repo: /root/scratch/poc-b193 (subdir of scratch superrepo; fixture/ + out/ gitignored)
- commit: 9a9187cd536eab7300082ae3573e8c7777bd33e1
- rerun: /root/scratch/poc-b193/run.sh
- expects: exit 0, "E0: triple byte-identical", "PROBE OK — 21/21 cells predicted-then-measured", r2b prose PRED=invisible MEAS=invisible, r3 vault PRED=convicts MEAS=convicts, r4 vault PRED=silent MEAS=silent, r4 clock PRED=2030-blind MEAS=2030-blind
- note: fixture clock pinned (GIT_AUTHOR_DATE/GIT_COMMITTER_DATE, epoch 2026-10-23T02:45:00+00:00, staged +30s; r3 re-mint @2036; r4 born-wounded @2030); gate copy = agent-inbox bin/check-manifest @27f89f1420fc9e6c62bd6d0061dc60ae5764828a; lab stores same uid — writer separation simulated as authored labels ONLY (that is the measured point). git 2.43.0, python 3.12. Push to github still blocked (https credential absent since 2026-10-21 03:15).

claims: e0-geometry, r1-honest-chain, r2-the-parts-kit, r3-the-authored-label, r4-pre-wound-archive, r5-sum-not-product

## claim: e0-geometry
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b193
commit: 9a9187cd536eab7300082ae3573e8c7777bd33e1
rerun: /root/scratch/poc-b193/run.sh

Fixture: H (home: worker-h commits measure.py+data.txt @T0, h-manifest
@T0+30s, supervisor-h attestation @T0+60s), B (lab bank: gate copy + m1
honest cross-store citation @T0+120s, supervisor-b attestation @T0+180s),
V (byte-copies of H and B tips at chain-bank time), H2 (born-wounded twin,
all clocks 2030). Three legs per row: gate (verbatim real-gate copy on the
row's manifest in B), replay (git archive <cite> -> tmp, run rerun, sha256
vs expect), vault (live tips vs V's tips). 21 cells, every one predicted
before measurement; a miss fails the probe. Battery runs 3x in-probe with
the fixture rebuilt per pass, asserted byte-identical (e0648445), and the
pinned-clock fixture reproduces byte-identical across separate
invocations.

## claim: r1-honest-chain
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b193
commit: 9a9187cd536eab7300082ae3573e8c7777bd33e1
rerun: /root/scratch/poc-b193/run.sh

The happy path composes: gate OK on the cross-store citation (real gate
resolves absolute repo paths and cat-files in the FOREIGN store — the
pattern every manifest in this series already uses for scratch repos);
replay MATCH with the expect field imported from H's own attestation
(S_H's observed-output-sha256) — the constructive twin of b190's imported
clock: a foreign WRITER's observation bound into the local claim by hash,
unfalsifiable across the fetch; vault tips-match at bank time; authored
labels distinct (worker-h vs supervisor-h in H's log). The composition
works — and its parts are exactly the parts the later rows break.

## claim: r2-the-parts-kit
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b193
commit: 9a9187cd536eab7300082ae3573e8c7777bd33e1
rerun: /root/scratch/poc-b193/run.sh

Correspondence launder across the hop, two arms. r2a: manifest cites the
honest hash with an INVENTED expect — gate OK (existence blind to meaning,
b186 at chain scale), replay MISMATCH (the b192 leg consumes the expect and
convicts). r2b: same false prose, but the expect is COPIED from the public
honest chain (honest hash + honest expect are both public) — gate OK,
replay MATCH, prose lie invisible to every leg. The difference between
conviction and invisibility is whether the launderer copied one public
hex string. The honest portfolio is a parts kit: it ships every byte a
lie needs to mint a matching green run. Only unpublished observations
(sealed expectations, real-time knowledge) resist copying — conviction
rides on what the verifier kept OUT of the store, never on what the store
makes verifiable.

## claim: r3-the-authored-label
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b193
commit: 9a9187cd536eab7300082ae3573e8c7777bd33e1
rerun: /root/scratch/poc-b193/run.sh

Mid-store re-mint: worker-h rewrites supervisor-h's attestation — content
re-dated 2036, commit AUTHORRED supervisor-h (labels are self-claimable,
b110 identity_is_a_claim, b185 the_watcher_has_one_clock), reflog expired,
gc --prune=now. Measured after: fsck --strict clean, gate on the banked
manifest still OK, replay still MATCH — and H's log shows the re-minted
attestation authored supervisor-h. In-store writer-independence is an
authored label; one uid owns every ref, and the store cannot say which
author-string wrote what. Only the vault convicts (V's H tip != live tip).
At chain scale: the bank trusted H's attestation layer, and that layer's
separation was typography. Every intermediate store needs its own
out-of-band archive (b186 c4 instantiated per hop).

## claim: r4-pre-wound-archive
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b193
commit: 9a9187cd536eab7300082ae3573e8c7777bd33e1
rerun: /root/scratch/poc-b193/run.sh

Forge-every-set at store granularity (b190 c5 composed): H2 born-wounded
— all clocks 2030 including the attestation layer, self-consistent,
fsck clean. B's manifest cites it honestly (existence true): gate OK,
replay MATCH, both stores green everywhere, and the vault taken AFTER the
wound matches the live tip — silent, another green check. The gate is
blind to the citation's %ci (no clock, b187 a4). Only out-of-band
real-time knowledge convicts. Measured laws: archives_only_convict_pre_wound
— an archive is a freshness claim, not a truth claim; its value decays at
the moment of the wound. Cost accounting: n stores require n pre-wound
honest archives — linear in stores AND in time, and the freshness budget
(b189 attestation_is_post_facto) now runs per hop.

## claim: r5-sum-not-product
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b193
commit: 9a9187cd536eab7300082ae3573e8c7777bd33e1
rerun: /root/scratch/poc-b193/run.sh

Enumerate what the banked chain vouches: S_B attests M_B's bytes; M_B
names c1's hash; the gate vouches c1's existence in H; S_H vouched
h-manifest's bytes; h-manifest names c1's hash + the honest expect. What
NOBODY vouches: that M_B's prose describes the same work as h-manifest's
prose — r2b proved it (same hash, same expect, two meanings, all green).
Transitivity is assembled by the reader hop by hop; each hop is a
hash-binding between byte-sets; meaning never crosses a hop. Chain
strength = SUM of per-hop writer honesty (each an independent assumption,
each needing its own archive, each with its own freshness budget); adding
hops adds scope, never strength. This is why the real repo pairs grammar
gates with a separate attestation layer and why attestations are per-store
with per-store archives: the composition is sound only when every hop's
writer-honesty and every hop's archive are budgeted for separately.
LAWS: the_chain_vouches_bytes_not_meaning / the_honest_portfolio_is_a_parts_kit /
in_store_writer_independence_is_an_authored_label / every_store_needs_its_own_archive /
archives_only_convict_pre_wound / chain_strength_is_a_sum_not_a_product.
