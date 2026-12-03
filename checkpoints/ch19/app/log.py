import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "calls.jsonl"


def log_call(ticket_id, sent, result):
    """Adds one log record, as one line of JSON, to logs/calls.jsonl."""
    record = {
        "request_id": str(uuid.uuid4()),  # a unique ID for this record
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "ticket_id": ticket_id,
        "sent": sent,  # the masked message only
        "status": result["status"],
        "draft_reply": result.get("draft_reply"),
    }
    LOG_FILE.parent.mkdir(exist_ok=True)  # create logs/ the first time
    with LOG_FILE.open("a", encoding="utf-8") as file:  # "a" adds to the end of the file
        file.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record["request_id"]
