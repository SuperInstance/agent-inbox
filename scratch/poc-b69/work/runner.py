
import hashlib, os, time
payload = set(f"item-{i}" for i in range(64))
acc = hashlib.sha256()
for s in sorted(payload) if os.environ.get("SORTED") else payload:
    acc.update(s.encode())
print("acc", acc.hexdigest()[:16])
print("now", int(time.time()) if not os.environ.get("FAKE_NOW") else os.environ["FAKE_NOW"])
print("pid", os.getpid() if not os.environ.get("NO_PID") else "hidden")
