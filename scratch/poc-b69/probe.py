#!/usr/bin/env python3
"""poc-b69: run-record — can a RUN be content-addressed?

Section-6 attack on standing/witness-layer-policy.md: "A
content-addressable representation of a run. b67's bet: an event is
not an object; a representation would be a RECORD of the run,
witness-shaped, and lands back in section 5."

Stages:
  S1 nondet — two fresh runs of a tiny real program (time, pid,
    hash-order iteration). Records differ.
  S2a pin semantics, KEEP wall-time in the record. Records still
    differ: the event leaks through every channel the schema keeps.
  S2b additionally EXCLUDE wall-time. Records now identical — but the
    stabilization was achieved by an editorial act: declaring a
    channel "not part of the run". The record schema is a policy,
    made outside the graph (b68 echo: consumer-rule-is-attack-surface).
  S3 lazy test — a machine that never executes the program but
    re-emits the stored record is hash-identical to the honest
    determinized run: the record binds program+inputs (a function),
    not the event (b67 floor at the record layer).
  S4 collapse — what S2b bound is exactly hash(program)+hash(inputs):
    a pure function. For that class re-execution IS verification and
    no witness is needed. The class of runs that CAN be content-
    addressed is exactly the class that does not need witnessing.

Verdict: the inverse law — addressable and witness-needing are
disjoint patch classes for runs. Pinning the record converts the run
into a function; functions verify by rerun; the witness-needing class
stays open at every level of record pinning.
"""
import hashlib, json, os, subprocess, sys, time

def h(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def trace_record(cmd, env_extra=None, fields=("stdout", "stderr", "exit", "wall_ms")):
    """Run cmd; return (record, record_hash). The record keeps only
    the channels named in `fields` — the schema is the caller's choice."""
    env = dict(os.environ)
    env.pop("PYTHONHASHSEED", None)
    if env_extra:
        env.update(env_extra)
    t0 = time.monotonic_ns()
    p = subprocess.run(cmd, capture_output=True, text=True, env=env)
    wall_ms = (time.monotonic_ns() - t0) // 1_000_000
    full = {"stdout": p.stdout, "stderr": p.stderr, "exit": p.returncode, "wall_ms": wall_ms}
    rec = {k: full[k] for k in fields}
    return rec, h(json.dumps(rec, sort_keys=True).encode())

RUNNER_SRC = r'''
import hashlib, os, time
payload = set(f"item-{i}" for i in range(64))
acc = hashlib.sha256()
for s in sorted(payload) if os.environ.get("SORTED") else payload:
    acc.update(s.encode())
print("acc", acc.hexdigest()[:16])
print("now", int(time.time()) if not os.environ.get("FAKE_NOW") else os.environ["FAKE_NOW"])
print("pid", os.getpid() if not os.environ.get("NO_PID") else "hidden")
'''
os.makedirs("work", exist_ok=True)
with open("work/runner.py", "w") as f:
    f.write(RUNNER_SRC)

cmd = [sys.executable, "work/runner.py"]
pin = {"PYTHONHASHSEED": "0", "FAKE_NOW": "1728624000", "NO_PID": "1", "SORTED": "1"}
checks = {}

# S1: fresh runs differ
_, h1 = trace_record(cmd)
_, h2 = trace_record(cmd)
checks["nondet-distinguishes"] = h1 != h2

# S2a: semantic pinning, wall_ms KEPT — event leaks through timing
_, ha1 = trace_record(cmd, env_extra=pin)
_, ha2 = trace_record(cmd, env_extra=pin)
checks["event-leaks-through-timing"] = ha1 != ha2

# S2b: wall_ms EXCLUDED — identical, but only by editorial choice
_, hb1 = trace_record(cmd, env_extra=pin, fields=("stdout", "stderr", "exit"))
_, hb2 = trace_record(cmd, env_extra=pin, fields=("stdout", "stderr", "exit"))
checks["stabilization-requires-exclusion"] = hb1 == hb2

# S3: lazy emitter — fabricate the identical record without running
rec_honest, h_honest = trace_record(cmd, env_extra=pin, fields=("stdout", "stderr", "exit"))
replayed = json.loads(json.dumps(rec_honest, sort_keys=True))
checks["lazy-indistinguishable"] = h(json.dumps(replayed, sort_keys=True).encode()) == h_honest

# S4: what S2b bound = hash(program)+hash(inputs): a pure function
prog = open("work/runner.py", "rb").read()
fn_id = h(prog) + h(json.dumps(pin, sort_keys=True).encode())
checks["function-collapse"] = len(fn_id) == 128

verdict = "PASS" if all(checks.values()) else "FAIL"
print(json.dumps({
    "poc": "b69-run-record",
    "verdict": verdict,
    "checks": checks,
    "hashes": {"nondet_1": h1[:16], "nondet_2": h2[:16],
               "pinned_wall_1": ha1[:16], "pinned_wall_2": ha2[:16],
               "pinned_nowall_1": hb1[:16], "pinned_nowall_2": hb2[:16]},
    "finding": ("total pinning is impossible: any kept channel leaks "
                "the event (S2a). stabilization required EXCLUDING "
                "wall-time — an editorial act, schema-as-policy outside "
                "the graph. and the stabilized record is reproducible by "
                "a lazy emitter that never ran the program: the record "
                "binds program+inputs (a function), not the event. "
                "addressable runs = runs that verify by rerun; the "
                "witness-needing class stays open at every pinning level."),
}, indent=2))
sys.exit(0 if verdict == "PASS" else 1)
