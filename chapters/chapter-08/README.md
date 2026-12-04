# Chapter 8: Validate the reply and handle missing fields

These are the steps from the “Build it: check the reply with a Pydantic model” section of chapter 8 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 9 of the 9 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: check the reply with a Pydantic model

You create `app/schema.py` with the `TicketReply` model. Then you add `draft_checked` to `app/structured.py`, so every reply is checked before you print it.

### Create the model

**Step 1.** In the file list on the left, right-click `app`, click New File, type `schema.py`, then press Enter.

What you see: An empty file named `schema.py` opens in the editor. The grey hint on line 1 goes away when you paste.

![Create the model, step 1](images/create-the-model-1.png)

**Step 2.** Paste these lines into the empty file:

File: `app/schema.py`

```python
from typing import Literal

from pydantic import BaseModel, Field
```

What you see: The editor shows the imports. `Literal` comes from Python’s `typing` module. `BaseModel` and `Field` come from Pydantic, which your Codespace already has.

![Create the model, step 2](images/create-the-model-2.png)

**Step 3.** Below the imports, leave two empty lines. Then add the model:

File: `app/schema.py`

```python
class TicketReply(BaseModel):  # the fields every reply must have
    category: Literal["Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other"]  # allowed values
    urgent: bool
    summary: str = Field(min_length=1)  # at least 1 character
    draft_reply: str = Field(min_length=1)
```

What you see: The editor shows the class with 4 fields. `BaseModel` in brackets gives `TicketReply` Pydantic’s checks. `Field` adds rules, such as a minimum length.

![Create the model, step 3](images/create-the-model-3.png)

### Check each reply in `structured.py`

**Step 1.** In the editor, open `app/structured.py`.

What you see: The file shows `FORMAT`, `draft_json` and the `if __name__` block from chapter 7.

![Check each reply in structured.py, step 1](images/check-each-reply-in-structured-py-1.png)

**Step 2.** Below the line `from prompts import DRAFT_TEMPLATE, fill`, add this line:

File: `app/structured.py`

```python
from schema import TicketReply
```

What you see: The imports now include `TicketReply`.

![Check each reply in structured.py, step 2](images/check-each-reply-in-structured-py-2.png)

**Step 3.** Below the line that starts with `return json.loads`, leave two empty lines. Then add `draft_checked`, and leave two empty lines below it too:

File: `app/structured.py`

```python
def draft_checked(ticket):
    data = draft_json(ticket)
    return TicketReply.model_validate(data)  # raises ValidationError if a field is wrong
```

What you see: The editor shows the new function under `draft_json`.

![Check each reply in structured.py, step 3](images/check-each-reply-in-structured-py-3.png)

**Step 4.** Select the last three lines of the file, from `if __name__ == "__main__":` down to `print(json.dumps(reply, indent=2, ensure_ascii=False))`.

What you see: The 3 lines of the `if __name__` block are highlighted.

![Check each reply in structured.py, step 4](images/check-each-reply-in-structured-py-4.png)

**Step 5.** Paste these lines in their place:

File: `app/structured.py`

```python
if __name__ == "__main__":
    reply = draft_checked(load_ticket("GH-1041"))
    print(reply)
```

What you see: The block now calls `draft_checked` and prints the checked object.

![Check each reply in structured.py, step 5](images/check-each-reply-in-structured-py-5.png)

- If you see `pydantic_core._pydantic_core.ValidationError`, read the lines under it. Each one names a field and says what was wrong with its value.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The 503 is an HTTP (HyperText Transfer Protocol) status code: a number the server sends back about your request. The app already tried 3 times. Wait a minute and run the command again.

### Test run

In the terminal, run the file:

```bash
python app/structured.py
```

```text
category='Fees' urgent=False summary='Student requests a refund for a duplicate hostel fee payment made via UPI.' draft_reply='Thank you for contacting the Greenhill College help desk. We have received your query regarding the duplicate fee payment. Please provide your 12-digit UPI transaction ID (UTR) and the payment date so we can investigate this issue. Please note that only the Accounts office approves refunds, and processing takes up to 15 working days after approval. We will get back to you within 1 working day.'
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch08/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch08/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
