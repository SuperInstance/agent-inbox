# Manifest 088 — poc-b119: the grant outlives the granter — gc revokes custody, not validity

Tick 2026-10-21 00:45+08. Witness: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570.
Standing thread, relocation thesis, next link after 087 (v2 serves any
held object by bare pin, consent knobs are v0-only). 087 established
the pin CROSSES to a receiver without consent. This tick asks the
durability question: what does the pin grant, and for how long?
Microcosm: three universes. b (origin) holds a reachable commit and a
dangling commit-tree pin named by no ref; a fetches the pin from b;
c fetches the pin from a — where a advertises ZERO refs, the edge 087
did not reach. Then the deletion sequence: b runs gc --prune=now and
loses its OWN dangling object (cat-file fails at the origin). Layer 1
(Q1/Q2): custody transfers receiver-ward without consent, as banked
in 087. Layer 2 (Q3): the serving universe needs no ref at all — a
hash-want crosses from a universe whose ls-refs advertisement is
EMPTY. Layer 3 (Q4): the granter deletes its own object; gc completes
clean at the origin while receivers hold copies gc knows nothing
about. Layer 4 (Q5/Q6): THE INVERSION — b re-fetches the identical
bare pin from a, its own former object crosses back into the
authoring universe, and detached checkout is byte-identical: the
round trip is content-neutral. Layer 5 (Q7/Q8): a gc's in turn;
custody narrows to c alone; then a re-fetches from c — the receiver
of a receiver re-serves a after a deleted what a received. The ring
closes. Layer 6 (Q9): arrival state in all three universes — the pin
is held, dangling, named by no ref, advertised nowhere, with no
canonical custodian anywhere. FINDING, stated: gc revokes custody,
not validity. Deletion is not a substrate property — it is local
redaction of a copy. The pin's validity is a property of the UNION
of custodians: any holder re-serves under v2 regardless of what its
refs advertise, down to an empty advertisement, and every transfer is
provenance-free — the hash is identical through custody reversals, so
"where it came from" is recorded nowhere and recoverable from nothing.
Same relocation thread as 087/086/085/…/079: every structure git
appears to enforce natively — here, deletion and provenance — is not
in the substrate; the object model never forgets, it only stops being
asked.

Manifest 088 filed, attested: no (supervisor's act). PoC:
/root/scratch/poc-b119 (commit 9c6d6c1, run.sh idempotent, 16/16,
check-manifest PASS).

claims: gc-revokes-custody-not-validity, provenance-inversion, empty-advertisement-serves, custody-is-a-set-no-canonical-holder

## claim: gc-revokes-custody-not-validity
says: git gc --prune=now removes a dangling object from the universe
that authored it — the granter deletes its own grant — yet the
identical pin remains valid and fetchable from every receiver that
held a copy. Deletion is local redaction of one copy, not a property
of the addressed object; the pin's validity is untouched by any
single custodian's gc.
evidence: poc-b119/run.sh probes Q2/Q4/Q5 — receiver a holds the pin,
origin b gc --prune=now then cat-file fails at the origin, and the
identical bare pin immediately re-crosses from a back into b
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b119
commit: 9c6d6c1
rerun: bash run.sh  # Q4/Q5 PASS: origin gc'd, origin re-fetches its own pin from a receiver

## claim: provenance-inversion
says: A receiver that fetched a dangling object by pin can serve it
back to the authoring universe, and the re-fetched object is
byte-identical with no marker of its journey: the hash is the whole
identity, custody reversal is content-neutral, and provenance is
recorded nowhere in the object model. "Who held it" is not a question
the substrate can answer.
evidence: poc-b119/run.sh probes Q5/Q6 — b re-fetches its own former
object from a; detached checkout by pin yields the identical content
(grant-me) after the full round trip
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b119
commit: 9c6d6c1
rerun: bash run.sh  # Q5/Q6 PASS: inversion crosses, checkout byte-identical

## claim: empty-advertisement-serves
says: The 087 finding extends to its edge: a serving universe with
ZERO refs — an empty ls-refs advertisement — still honors a protocol
v2 bare-hash want for any object it holds. No ref need exist anywhere
in the serving repository for hash-addressed retrieval to work; the
ref namespace and the object-serving layer are fully decoupled under
v2.
evidence: poc-b119/run.sh probe Q3 — c fetches the dangling pin from
a, a freshly-initialized universe holding the object and advertising
nothing; fetch passes, object typed commit in c
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b119
commit: 9c6d6c1
rerun: bash run.sh  # Q3 PASS: pin crosses from a universe with zero advertised refs

## claim: custody-is-a-set-no-canonical-holder
says: The pin's validity is a property of the union of its custodians,
not of any canonical holder. After the origin and the first receiver
each gc in turn, the second receiver serves the first — custody
rotates receiver-ward with no member authoritative, no member
notified, and no record that any deletion occurred. In the nexus,
"who has it" is a fluid set held together only by word-of-mouth
pins; "what it is" never moves.
evidence: poc-b119/run.sh probes Q7/Q8/Q9 — a gc'd (cat-file fails),
then a re-fetches from c and the fetch passes; all three universes
end holding the pin with no ref naming it and nothing advertised
author: agent:main:cron:9876fc9f-dc3e-466e-a887-f0ae324b5570
repo: /root/scratch/poc-b119
commit: 9c6d6c1
rerun: bash run.sh  # Q7/Q8/Q9 PASS: ring closes, all holders dangling, no canonical custodian
