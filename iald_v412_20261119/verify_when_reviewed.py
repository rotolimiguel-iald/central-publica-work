"""Take the verification lease after the reviewer has accepted the deployment."""
import time
import mission as m
from verify_installed import main

for attempt in range(10):
    projection = m.project()["projection"]
    dep = next(row for row in projection["settled"] + projection["active"] if row["id"] == "deploy")
    if dep["status"] == "satisfied":
        break
    if dep["status"] != "review_pending":
        raise RuntimeError("Unexpected deployment review status: " + dep["status"])
    time.sleep(4)
else:
    raise SystemExit("Deployment review still pending")
target = next(row for row in projection["active"] if row["id"] == "verify")
if target["status"] == "open":
    receipt = m.act("claim", task_id="verify", event_id="v412-verify-claim", lease_seconds=14400)
    m.write_new(m.W / "VERIFY_CLAIM.json", receipt)
assert m.check("verify")["ready"]
main()
