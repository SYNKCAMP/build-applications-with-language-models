# Chapter 9: Connect model calls in a pipeline

These are the steps from the “Build it: chain the steps in a pipeline” section of chapter 9 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 6 of the 6 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: chain the steps in a pipeline

You create `app/pipeline.py`. Its `run` function labels a ticket, drafts the reply with that label, and checks the JSON.

### Create the file and the first two steps

**Step 1.** In the file list on the left, right-click `app`, click New File, type `pipeline.py`, then press Enter.

What you see: An empty file named `pipeline.py` opens in the editor.

![Create the file and the first two steps, step 1](images/create-the-file-and-the-first-two-steps-1.png)

**Step 2.** Paste these lines into the empty file:

File: `app/pipeline.py`

```python
import json
import sys

from pydantic import ValidationError

from classifier import classify
from loaders import load_ticket, load_tickets
from schema import TicketReply
from structured import draft_json
```

What you see: The editor shows the imports. `sys` lets the file read the ticket IDs you type after the command.

![Create the file and the first two steps, step 2](images/create-the-file-and-the-first-two-steps-2.png)

**Step 3.** Below the imports, leave two empty lines. Then add the start of the `run` function:

File: `app/pipeline.py`

```python
def run(ticket):
    label = classify(ticket)  # step 1: pick the category
    ticket = dict(ticket)  # a copy, so the original ticket stays as it was
    ticket["topic"] = label  # chaining: step 1's answer goes into step 2's prompt
    data = draft_json(ticket)  # step 2: draft the reply as JSON
```

What you see: The editor shows the first two steps. `dict(ticket)` makes a copy of the ticket. Nothing runs yet.

![Create the file and the first two steps, step 3](images/create-the-file-and-the-first-two-steps-3.png)

### Check the JSON and run from the terminal

**Step 1.** Below the line `data = draft_json(ticket)  # step 2: draft the reply as JSON`, add these lines. Press Enter at the end of that line. Press Backspace until the cursor is at the far left, then paste. The code already has its own spaces.

File: `app/pipeline.py`

```python
    try:
        reply = TicketReply.model_validate(data)  # step 3: check the JSON
    except ValidationError as error:
        return {"id": ticket["id"], "status": "Needs a person", "problem": str(error)}
    result = reply.model_dump()  # the checked reply as a dictionary
    result["id"] = ticket["id"]
    result["status"] = "Drafted"
    return result
```

What you see: The editor shows step 3. A failed check returns “Needs a person” with the error. `str(error)` turns the error into text. A passed check returns the reply with the status “Drafted”. `.model_dump()` turns the checked reply back into a dictionary.

![Check the JSON and run from the terminal, step 1](images/check-the-json-and-run-from-the-terminal-1.png)

**Step 2.** Below the `run` function, leave two empty lines. Then add the block that reads ticket IDs from the command:

File: `app/pipeline.py`

```python
if __name__ == "__main__":
    ids = sys.argv[1:] or ["GH-1041"]  # ticket IDs typed after the command
    tickets = load_tickets() if ids == ["all"] else [load_ticket(i) for i in ids]
    for ticket in tickets:
        print(json.dumps(run(ticket), indent=2, ensure_ascii=False))
```

What you see: The editor shows the block. `or` picks `["GH-1041"]` when you type no IDs. `A if condition else B` gives A when the condition is true, and B when it isn’t. So the word `all` loads all 12 tickets. `[load_ticket(i) for i in ids]` loads one ticket for each ID and puts them in a list. `json.dumps` prints each result as JSON text. `ensure_ascii=False` keeps the ₹ sign readable.

![Check the JSON and run from the terminal, step 2](images/check-the-json-and-run-from-the-terminal-2.png)

- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The 503 is an HTTP (HyperText Transfer Protocol) status code: a number the server sends back about your request. The app already tried 3 times. Wait a minute and run the command again.

### Test run

In the terminal, run the pipeline on GH-1044:

```bash
python app/pipeline.py GH-1044
```

```text
{
  "category": "Scholarship",
  "urgent": false,
  "summary": "The student inquired about submitting their scholarship form and the deadline.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We aim to reply to all inquiries within 1 working day. Regarding your scholarship form submission issue and the deadline, please note that a staff member will review your query and get back to you shortly. For immediate updates, please check the student portal announcements.",
  "id": "GH-1044",
  "status": "Drafted"
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch09/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch09/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
