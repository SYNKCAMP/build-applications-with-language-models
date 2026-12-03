import json
from pathlib import Path

from loaders import load_tickets
from pipeline import run_and_log


def decision(result):
    """Turns the pipeline's status into one of the 4 capstone decisions."""
    if result["status"] == "Declined":
        return "Decline"
    if result["status"] == "Needs a person":
        return "Send to a person"
    if result.get("citations"):
        return "Draft with a passage"
    return "Draft now"


results = []
print(f"{'Ticket':8} {'Category':12} {'Urgent':6}  {'Status':22} Decision")
for ticket in load_tickets():
    result = run_and_log(ticket)
    result["decision"] = decision(result)
    results.append(result)
    print(f"{ticket['id']:8} {result.get('category', '-'):12} {str(result.get('urgent', '-')):6}  "
          f"{result['status']:22} {result['decision']}")

Path("outputs").mkdir(exist_ok=True)
Path("outputs/capstone.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
print("All 12 results saved in outputs/capstone.json")
