# poc-b74 — nexus addressing: the pin is exogenous

Microcosm in the git-as-substrate series (standing directive:
prospector). Question: git gives content-addressing for free, so the
"nexus" — hashes as correlation points — should be the purest
substrate-native primitive. What breaks at micro scale?

`probe.py` builds throwaway repos and asks five questions. 5/5 PASS
on git 2.43.0 / python 3.12.

## Checks

| check | question | answer |
|---|---|---|
| c1 one-pin-two-entries | same bytes at two paths — one object or two? | one blob, two tree entries |
| c2 pin-is-bytes-not-meaning | does the pin track meaning? | no — bytes only; same bytes, opposite intents → one pin |
| c3 self-pin-impossible | can content name its own pin? | no — requires H(C(P))==P, a fixed point; iteration doesn't converge; the pin always lands outside the content |
| c4 exogenous-pin-history-local | what does moving a name-tag leave behind? | both clones resolve only the new target; the abandoned tag object leaks into LOCAL clones (hardlinked odb) but not file:// clones; no nexus reflog shipped either way — pointer-history leakage depends on clone mode, not mover intent |
| c5 byte-equality-is-not-intent | does identical hashing certify intended correlation? | no — empty INTENT.md with opposite intents shares blob e69de29b AND tree a2ebf38a across independent repos; commits differ |

## Finding

The nexus is two pins pretending to be one. The content-pin is
permanent, portable, and blind to intent. The name-pin (tag/branch)
carries intent and is mutable, and its history is not part of the
shared substrate — plus it leaks through local clones in a way the
mover cannot control. A substrate-native nexus claim therefore has to
bind purpose→hash in a versioned object of its own (a manifest with
author + attestation, per the manifest discipline), or every reader
decides for herself what the pin was for — pairwise coherence at
best, same residue class as b70 (dereference floor), b73
(self-description).

Rerun: `python3 probe.py`
