# Chapter 17: Log prompts and replies for review

These are the steps from the “Build it: log each ticket to a JSON Lines file” section of chapter 17 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 10 of the 10 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: log each ticket to a JSON Lines file

You create `app/log.py` and add `run_and_log` to the pipeline. Save each file after you edit it.

### Create the log file

**Step 1.** In the file list on the left, right-click `app`, click New File, type `log.py`, then press Enter.

What you see: The editor opens an empty file. The grey hint on line 1 goes away when you paste.

![Create the log file, step 1](images/create-the-log-file-1.png)

**Step 2.** Add these lines to `app/log.py`:

File: `app/log.py`

```python
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "calls.jsonl"
```

What you see: `Path` builds file paths. `LOG_FILE` points to `logs/calls.jsonl` in the kit folder. Nothing runs yet.

![Create the log file, step 2](images/create-the-log-file-2.png)

**Step 3.** Leave two blank lines. Then add the start of the `log_call` function:

File: `app/log.py`

```python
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
```

What you see: The function builds one record as a dictionary. Nothing runs yet.

![Create the log file, step 3](images/create-the-log-file-3.png)

**Step 4.** Below the closing `}` of `record`, add these lines inside the function:

File: `app/log.py`

```python
    LOG_FILE.parent.mkdir(exist_ok=True)  # create logs/ the first time
    with LOG_FILE.open("a", encoding="utf-8") as file:  # "a" adds to the end of the file
        file.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record["request_id"]
```

What you see: `mkdir` creates the `logs/` folder if it is missing. `json.dumps` turns the record into one line of JSON text. `ensure_ascii=False` keeps characters such as ₹ readable. Nothing runs yet.

![Create the log file, step 4](images/create-the-log-file-4.png)

### Log each ticket in the pipeline

**Step 1.** In the editor, open `app/pipeline.py`.

What you see: The editor shows the imports, `DECLINE` and the `run` function.

![Log each ticket in the pipeline, step 1](images/log-each-ticket-in-the-pipeline-1.png)

**Step 2.** Below the line `from loaders import load_ticket, load_tickets`, add this line:

File: `app/pipeline.py`

```python
from log import log_call
```

What you see: The pipeline can now call `log_call`. Nothing runs yet.

![Log each ticket in the pipeline, step 2](images/log-each-ticket-in-the-pipeline-2.png)

**Step 3.** Below the `run` function, after its last line `return result`, leave two blank lines and add these lines. Leave two blank lines below them too:

File: `app/pipeline.py`

```python
def run_and_log(ticket):
    result = run(ticket)
    log_call(ticket["id"], mask(ticket["message"]), result)  # log the masked message, never the raw one
    return result
```

What you see: `run_and_log` runs a ticket and logs the masked message. Nothing runs yet.

![Log each ticket in the pipeline, step 3](images/log-each-ticket-in-the-pipeline-3.png)

**Step 4.** Near the end of the file, replace the line `print(json.dumps(run(ticket), indent=2, ensure_ascii=False))` with this line:

File: `app/pipeline.py`

```python
        print(json.dumps(run_and_log(ticket), indent=2, ensure_ascii=False))
```

What you see: The last line now calls `run_and_log` instead of `run`. Nothing runs yet.

![Log each ticket in the pipeline, step 4](images/log-each-ticket-in-the-pipeline-4.png)

**Step 5.** In the terminal, run:

```bash
python app/pipeline.py GH-1050
```

What you see: The terminal prints the result for GH-1050, with status “Waiting for approval”. The app also creates `logs/calls.jsonl`.

```text
{
  "category": "IT account",
  "urgent": false,
  "summary": "The student cannot log in to the library portal due to a locked account.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We will reply to your request within 1 working day. Since you are having trouble accessing your IT account, please visit our self-service password reset page at https://id.greenhill.example.edu/reset. Please note that the help desk never asks for your password or OTP. A staff member from IT support will review your request before it is finalized.",
  "id": "GH-1050",
  "status": "Waiting for approval",
  "problems": []
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Log each ticket in the pipeline, step 5](images/log-each-ticket-in-the-pipeline-5.png)

- If you see `ModuleNotFoundError: No module named 'log'`, check that you saved the file as `app/log.py`.
- If you see `NameError: name 'log_call' is not defined`, add `from log import log_call` below the `loaders` import.
- If you see `tail: cannot open 'logs/calls.jsonl' for reading: No such file or directory`, run the pipeline first. `log_call` creates the file with its first record.

### Test run

In the terminal, print the last line of the log:

```bash
tail -n 1 logs/calls.jsonl
```

```text
{"request_id": "4b3a3ba4-e5c9-493d-adca-cdc2bd9871de", "time": "2026-12-03T16:10:50+00:00", "ticket_id": "GH-1050", "sent": "My library portal login is locked. Please call me on [PHONE] or write to [EMAIL].", "status": "Waiting for approval", "draft_reply": "Thank you for contacting the Greenhill College help desk. We will reply to your request within 1 working day. Since you are having trouble accessing your IT account, please visit our self-service password reset page at https://id.greenhill.example.edu/reset. Please note that the help desk never asks for your password or OTP. A staff member from IT support will review your request before it is finalized."}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

The terminal prints one line of JSON. Its `sent` field shows `[PHONE]` and `[EMAIL]`, not the real phone number and email.

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch17/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch17/. .
```

The command replaces your files in `app/`, `data/` and `tests/` with the files as they stand after this chapter.
