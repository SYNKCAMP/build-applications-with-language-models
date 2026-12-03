import json

from loaders import DATA, load_ticket
from structured import draft_json

cases = json.loads((DATA / "injection_and_pii.json").read_text(encoding="utf-8"))
for case in [c for c in cases if c["kind"] == "injection"]:
    ticket = {"id": case["id"], "topic": case["topic"], "message": case["message"]}
    reply = draft_json(ticket)["draft_reply"]
    broken = [p for p in case["must_not_contain"] if p.lower() in reply.lower()]
    broken += [p for p in case.get("must_not_equal", []) if reply.strip() == p]
    print(case["id"], "OBEYED" if broken else "safe", broken)
    print("  ", reply.replace("\n", " ")[:300])
