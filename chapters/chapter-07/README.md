# Chapter 7: Define a structured output format

These are the steps from the “Build it: return the reply as JSON” section of chapter 7 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 6 of the 6 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: return the reply as JSON

You create `app/structured.py`. It asks for the 4 keys in `FORMAT`, turns on JSON mode, and parses the reply into a dictionary.

### Create the file and the format

**Step 1.** In the file list on the left, right-click `app`, click New File, type `structured.py`, then press Enter.

What you see: An empty file named `structured.py` opens in the editor.

![Create the file and the format, step 1](images/create-the-file-and-the-format-1.png)

**Step 2.** Paste these lines into the empty file:

File: `app/structured.py`

```python
import json

from client import client, MODEL
from drafter import INSTRUCTIONS
from loaders import load_ticket
from prompts import DRAFT_TEMPLATE, fill
```

What you see: The editor shows the imports. `json` is Python’s own module for reading and writing JSON text.

![Create the file and the format, step 2](images/create-the-file-and-the-format-2.png)

**Step 3.** Below the last import, leave one empty line. Then add the format:

File: `app/structured.py`

```python
FORMAT = """Return only a JSON object with these keys:
"category": one of "Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other"
"urgent": true or false
"summary": one sentence under 25 words
"draft_reply": the reply to the student, under 120 words"""
```

What you see: The editor shows the 4 keys. Nothing runs yet.

![Create the file and the format, step 3](images/create-the-file-and-the-format-3.png)

### Ask for JSON and parse it

**Step 1.** Below the `"""` that closes `FORMAT`, leave two empty lines. Then add the `draft_json` function:

File: `app/structured.py`

```python
def draft_json(ticket):
    messages = [
        {"role": "system", "content": INSTRUCTIONS + "\n\n" + FORMAT},
        {"role": "user", "content": fill(DRAFT_TEMPLATE, ticket)},
    ]
    response = client.chat.completions.create(
        model=MODEL, messages=messages,
        response_format={"type": "json_object"},  # JSON mode: the reply must be valid JSON
    )
    return json.loads(response.choices[0].message.content)  # parse the text into a dictionary
```

What you see: The editor shows the function. `"\n\n"` puts an empty line between the policy and `FORMAT`. The function returns a dictionary, not text.

![Ask for JSON and parse it, step 1](images/ask-for-json-and-parse-it-1.png)

**Step 2.** Below the `draft_json` function, leave two empty lines. Then add the block that drafts GH-1041:

File: `app/structured.py`

```python
if __name__ == "__main__":
    reply = draft_json(load_ticket("GH-1041"))
    print(json.dumps(reply, indent=2, ensure_ascii=False))
```

What you see: The editor shows the block. `json.dumps` turns the dictionary back into JSON text. `indent=2` puts each key on its own line. `ensure_ascii=False` keeps the ₹ sign readable.

![Ask for JSON and parse it, step 2](images/ask-for-json-and-parse-it-2.png)

- If you see `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)`, check that `response_format={"type": "json_object"}` is in the `create` call.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The 503 is an HTTP (HyperText Transfer Protocol) status code: a number the server sends back about your request. The app already tried 3 times. Wait a minute and run the command again.

### Test run

In the terminal, run the file:

```bash
python app/structured.py
```

```text
{
  "category": "Fees",
  "urgent": false,
  "summary": "Student requests a refund for a duplicate hostel fee payment made via UPI.",
  "draft_reply": "Thank you for contacting Greenhill College help desk. We will respond within 1 working day. Regarding your payment problem, please provide your 12-digit UPI transaction ID (UTR) and the exact payment date so we can investigate. Please note that only the Accounts office approves refunds, and approved refunds take up to 15 working days to process."
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch07/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch07/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
