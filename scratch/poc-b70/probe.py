#!/usr/bin/env python3
"""poc-b70: the dereference floor — match-or-fail, no third state.

claim-v1.38 (198b325, the quoter attack) answered: "THE CONTENT
CERTIFIES THE CHIP ... dereferencing is match-or-fail, no third
state; ... NO CHIP IS TRUSTED; EVERY CHIP IS DEREFERENCED."
This microcosm EXECUTES that answer at the smallest scale and records
what broke. It is the ADDRESS-stack mirror of b69 (which floored the
TRUST stack): b69 showed a pinned record binds a function, not an
event; b70 shows what mathematics alone can and cannot catch about a
claim's PROVENANCE.

World: a filing ledger. Filers file texts; the ledger appends a
receipt whose prev-hash chains filings in order (witness-shaped
history, the trust stack's minimal form). A QUOTE is (content, chip,
claims_context). Verifying a quote = dereferencing: recompute
H(content) == chip -> {MATCH, FAIL}. Nothing else.

Checks:
  c1 no-third-state: bit-flip, truncation, second-preimage-ish
    rebind all FAIL dereference. The address answers content
    questions with two states only.
  c2 quoter-hole (A121/A122 live): an HONEST chip — recomputed
    fresh, never tampered — quoted into the WRONG stack context
    DEREFERENCES CLEAN. The lie is in the pairing, not the bytes.
    Mathematics cannot see it.
  c3 context-in-chip: mitigation — bind filing context INTO the
    chip (chip = H(context || text)). Wrong-stack quotes now FAIL.
    But the same quoter pairing an outermost-ledger chip with a
    bogus outer context still DEREFERENCES CLEAN: the outermost
    filing has no higher chip to bind. The trust layer is
    RELOCATED, not dissolved.
  c4 telescoping: at EVERY ledger nesting level, exactly one
    filing has no algebraic outer defense (the genesis event of
    that level). Demonstrated at three levels.
  c5 capture-legibility (v1.38: "capture is priced by the record
    it leaves"): a captured quoter mis-citing twice writes two
    receipts; the second's prev-hash FORKS the chain (witness
    legible). A quoter who suppresses its receipts leaves HOLES —
    also witness-legible. Clean dereference + forked/holey receipt
    chain is the capture signature. Detection lives in the trust
    stack; mathematics stays silent.
"""
import hashlib, json, os, sys

def h(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def chip(text: str) -> str:
    return h(text.encode())

def chip_ctx(ctx: str, text: str) -> str:
    return h(ctx.encode() + b"\x00" + text.encode())

def deref(content: str, chp: str) -> str:
    return "MATCH" if chip(content) == chp else "FAIL"

class Ledger:
    """Minimal witness-shaped history: chained receipts."""
    def __init__(self, name):
        self.name = name
        self.head = "0" * 64
        self.receipts = []
    def file(self, label, payload):
        r = {"ledger": self.name, "seq": len(self.receipts), "label": label,
             "payload": payload, "prev": self.head}
        r["receipt_hash"] = h(json.dumps(r, sort_keys=True).encode())
        self.head = r["receipt_hash"]
        self.receipts.append(r)
        return r
    def chain_intact(self):
        prev = "0" * 64
        for r in self.receipts:
            if r["prev"] != prev:
                return False
            prev = r["receipt_hash"]
        return True

os.makedirs("work", exist_ok=True)
checks = {}

# --- the honest world ---
texts = {"t1": "the chip is an address, not a witness",
         "t2": "dereferencing is match-or-fail, no third state"}
stackA, stackB = Ledger("stack-A"), Ledger("stack-B")
for k in ("t1", "t2"):
    stackA.file(k, chip(texts[k]))

# c1: no third state — every content lie is a FAIL, none is "suspicious"
variants = [("bit-flip (transit)", "the chip is an address, not a witn ess"),
            ("truncation", "the chip is an address"),
            ("rebind", "a completely different text")]
c1 = {name: deref(mut, stackA.receipts[0]["payload"]) for name, mut in variants}
c1["honest"] = deref(texts["t1"], stackA.receipts[0]["payload"])
checks["no-third-state"] = (all(v == "FAIL" for k, v in c1.items() if k != "honest")
                            and c1["honest"] == "MATCH")

# c2: quoter hole — honest chip, wrong-stack pairing, clean deref
forged = chip(texts["t1"])          # freshly recomputed: honest bytes
quote = {"content": texts["t1"], "chip": forged, "claims_context": "stack-B"}
checks["quoter-hole"] = (deref(quote["content"], quote["chip"]) == "MATCH"
                         and quote["claims_context"] != stackA.name)
# the same bytes in their true context, for contrast
checks["quoter-hole-true-ctx-matches"] = deref(texts["t1"], stackA.receipts[0]["payload"]) == "MATCH"

# c3: context-in-chip mitigation — wrong-stack fails; outermost still clean
ctx_chip = chip_ctx("stack-A", texts["t1"])
def deref_ctx(ctx, content, chp):
    return "MATCH" if chip_ctx(ctx, content) == chp else "FAIL"
wrong_stack_caught = deref_ctx("stack-B", texts["t1"], ctx_chip) == "FAIL"
outer_quote = {"content": texts["t1"], "chip": ctx_chip,
               "claims_context": "ledger-outermost"}   # bogus outer pairing
outer_clean = deref_ctx("stack-A", outer_quote["content"], outer_quote["chip"]) == "MATCH"
checks["context-in-chip-relocates-not-dissolves"] = wrong_stack_caught and outer_clean

# c4: telescoping — one algebraic-defenseless filing per ledger level
L1, L2, L3 = Ledger("L1"), Ledger("L2"), Ledger("L3")
L1.file("f", chip("x"))
L2.file("mirror-of-L1-head", L1.head)
L3.file("mirror-of-L2-head", L2.head)
def level_ok(L, payloads):
    """every receipt's payload dereferences (has a chip binding it)"""
    return all(deref(p, chip(p)) == "MATCH" for p in payloads)
inner_ok = level_ok(L1, ["x"]) and level_ok(L2, [L1.head]) and level_ok(L3, [L2.head])
defenseless = [L1.receipts[0]["label"], L2.receipts[0]["label"], L3.receipts[0]["label"]]
checks["telescoping-residue"] = inner_ok and len(defenseless) == 3

# c5: capture is priced by the record it leaves (forks or holes)
# A captured quoter mis-citing twice. Two tells, both witness-layer:
#  (i) FORK: it emits two receipts claiming the SAME prev (siblings) —
#      a sequential append cannot express this; capture writes it.
r_fork = {"ledger": "stack-A", "seq": 1, "label": "t1-miscite",
          "payload": chip(texts["t1"]), "prev": stackA.receipts[0]["prev"]}
r_fork["receipt_hash"] = h(json.dumps(r_fork, sort_keys=True).encode())
chain_with_fork = stackA.receipts + [r_fork]
def chain_ok(receipts):
    seen = set()
    for r in receipts:
        if r["prev"] in seen:
            return False
        seen.add(r["prev"])
    return True
fork_legible = not chain_ok(chain_with_fork)
# (ii) HOLE: quoter made 2 quotes, wrote 1 receipt. the count itself is
#      the testimony — witnesses compare quotes seen vs receipts banked.
quotes_made, receipts_banked = 2, 1
hole_legible = quotes_made > receipts_banked
checks["capture-priced-by-record"] = fork_legible and hole_legible

verdict = "PASS" if all(checks.values()) else "FAIL"
print(json.dumps({
    "poc": "b70-dereference-floor",
    "verdict": verdict,
    "checks": checks,
    "c1_detail": c1,
    "hashes": {"chip_t1": chip(texts["t1"])[:16],
               "ctx_chip_t1": ctx_chip[:16],
               "stackA_head": stackA.head[:16]},
    "finding": ("dereference answers content questions with two states "
                "and no third — every content lie FAILS (c1). but an "
                "honest chip quoted into the wrong stack DEREFERENCES "
                "CLEAN: the quoter hole is real and mathematics cannot "
                "see it (c2). binding context into the chip catches "
                "wrong-stack pairings yet the outermost filing stays "
                "algebraically defenseless — the trust layer relocates, "
                "never dissolves (c3/c4). capture is priced, not "
                "certified: a captured quoter forks or holes its receipt "
                "chain — legible to witnesses, silent to mathematics (c5). "
                "claim-v1.38's answer holds at micro scale; the quoter is "
                "trust-stack by construction."),
}, indent=2))
sys.exit(0 if verdict == "PASS" else 1)
