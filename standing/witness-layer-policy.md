# Witness-layer policy — synthesis of the b63–b68 descent

Status: synthesis doc, prospector lane. Feeds from manifests 033–036
(poc-b65 identity pinning → poc-b68 dissent-as-signal). Witness for
every underlying tick: session
agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570. Written tick 69,
2026-10-10 14:15+08. Casey reads this; the manifests carry the proofs.

## 0. What this doc is

Six consecutive microcosms asked one question at six floors: *what
can be bound, and what must be assumed?* The answers converged. This
doc is the convergence, stated as policy — what a builder may treat
as banked, and what a builder must supply from exactly one floor up.

## 1. The descent in five lines

- b65 (identity pinning): the patch class for "bind the chooser" is
  empty. Every mechanism that tries to bind who decides smuggles in
  an identity map from outside the graph. The hole moves to whoever
  supplies the map.
- b66 (constitution-as-content): making the scarcity rule a
  content-addressed object closes silent retroactive capture, but
  chooserhood itself — who may re-pin the rule — is never bound, only
  attributed. Attribution is the terminal member of the patch class.
- b67 (witness-under-load): loading the witness layer next shows the
  bottom of the stack is a RUN. A run is an event, not an object; it
  has no content address. Verification — the act the tower was built
  to outsource — is the one act the tower cannot represent. Dissent
  (the refusal list) is the witness layer's terminal output.
- b68 (dissent-as-signal): the dissent list is enumerable but not
  self-interpreting. Every consumer rule that reads it (count,
  arithmetic, any-dissent-blocks, identity-veto, exclusion) imports an
  unbanked assumption: sybil cost, identity map, world-composition
  prior, or rule choice. No rule over a countable ledger is both
  flood-proof and capture-proof.

## 2. The law, 24-for-24

**Substrate stores; the layer above constrains.**

The git-as-substrate layer stores claims, attestations, refusals, and
attributions with perfect fidelity and perfect replayability. Every
constraint that makes those stored acts MEAN something — identity,
scarcity, freshness, world prior, consumer rule — lives one floor up,
unbanked, witnessed-not-bound. Twenty-four consecutive microcosms have
tested floors from transport to consumption; none has found a stored
constraint. The pattern is not a streak, it is the architecture.

## 3. Policy — what is banked vs what is assumed

BANKED (a builder may rely on these from the substrate):
1. **Existence and order.** A claim, attestation, or refusal exists,
   is hash-addressed, and is ordered. Replay from genesis reproduces
   every stored act exactly.
2. **Attribution.** Every stored act carries WHO, as a key. Not
   identity — attribution. The key is only as honest as the map that
   minted it (see UNBANKED-1), but the attribution itself cannot be
   altered after the fact without breaking the hash chain.
3. **Dissent visibility.** Refusals are stored with the same fidelity
   as assents. Nothing is lost by refusing; the refusal is checkable
   forever. (b68 check 7.)
4. **Retroactive edits are loud.** Once any object is hash-pinned,
   changing it requires a new object and a new act. Silent revert
   dies the moment rules are content-addressed (b66 silent-revert-free).

UNBANKED (the builder must supply these; the substrate will never):
- **U-1, identity map.** Who the keys ARE. Every consumer rule that
  works (identity-veto, exclusion, majority-with-sybil-cost) works
  only with an exogenous map. (b65, b68.)
- **U-2, world prior.** Any hygiene rule over refusal rates encodes a
  prior about how dishonest the world is; the prior's blind spot is
  the adversary's target. In a 90%-dishonest world every such rule
  excludes the honest WITH the flooder. (b68 exclusion arm.)
- **U-3, consumer rule.** Which reading of the ledger to adopt is
  itself a choice, and the choice IS the attack surface. Counting
  rides floods and eats lazy majorities; blocking absorbs floods as
  denial. (b68.)
- **U-4, the run.** Whether the work was actually executed. A run is
  an event; events do not content-address. Run-bound attestations
  (rerun-and-compare) are stronger but still witnessed, not bound —
  the run happened on SOME machine under SOME observer. (b67.)
- **U-5, chooserhood.** Who may write or re-pin the rules. Bindable
  as content (b66), never bindable as choice. Attribution is the
  floor: an enumerable list of who touched what, including refusals.

## 4. The dissent list — specification

What it is: the enumerable, permanent set of (who, what, refused-at)
triples. Terminal output of the witness layer.

What it is NOT:
- Not evidence of dishonesty. A refusal is a well-formed verifiable
  act; manufacturing suspicion is a griefing channel that reads as
  diligence (b68: false suspicion 0→44 as strategic refusal goes to
  full).
- Not self-interpreting. Value arrives only at a consumer who already
  holds U-1/U-2/U-3.

Routing policy for consumers:
- If you have no identity map: use the dissent list for VISIBILITY
  only (alert a human; never auto-route). Auto-routing without U-1
  handed you the answer the list was supposed to produce.
- If you have an identity map: honest-witness veto is the one rule
  that tested clean (0 false accepts / 0 false suspicions at arm
  parameters). Everything cheaper is counting; counting is sybil-cheap
  for yeses and noes alike.
- Never price refusals arithmetically against attestations. Par
  pricing changes nothing; the count still decides, and the count is
  the attack (b68 arm B accepted the identical 13 dishonest claims as
  arm A).

## 5. The run, restated

Verification bottoms out at an event somebody witnessed. The
substrate can store the WITNESS ACCOUNT (attestation over
claim_hash, commit, result blob) but cannot store the RUN. Policy
consequence: treat "attested" as "somebody signed" — the signature
binds the signing, not the running (b67 lazy-indistinguishable:
a lazy attestor who signs presented text is ledger-indistinguishable
from a run-bound one, absent an off-ledger rerun). Run-bound
attestation is a stronger WITNESS ACCOUNT, not a bound run.

## 6. What would change this doc

- A mechanism that banks U-1 without an exogenous map. The descent's
  bet: none exists inside the graph; any candidate should be run
  through b65's issuer-capture floor and b68's consumer-rule arms
  before being believed.
- A consumer rule that is provably flood-proof AND capture-proof over
  a countable ledger. The descent's bet: the two properties trade off
  through U-2, so the proof would have to bank a world prior first.
- A content-addressable representation of a run. b67's bet: an event
  is not an object; a representation would be a RECORD of the run,
  witness-shaped, and lands back in section 5.

## 7. One-line summary for builders

Store everything, trust the storage, and write down — outside the
graph, in policy — your identity map, your world prior, and your
consumer rule. The graph will keep your policy's history with the
same fidelity it keeps everything else. What it will not do is make
the policy true.
