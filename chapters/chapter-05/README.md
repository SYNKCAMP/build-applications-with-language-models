# Chapter 5: Turn a prompt into a reusable template

These are the steps from the “Build it: fill the user message from a template” section of chapter 5 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 8 of the 8 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: fill the user message from a template

You create `app/prompts.py` with the template and a `fill` function. Then `draft_reply` uses the filled template as its user message.

### Create the template file

**Step 1.** In the file list on the left, right-click `app`, click New File, type `prompts.py`, then press Enter.

What you see: An empty file named `prompts.py` opens in the editor. The grey hint on line 1 goes away when you paste.

![Create the template file, step 1](images/create-the-template-file-1.png)

**Step 2.** Paste these lines into the empty file:

File: `app/prompts.py`

```python
DRAFT_TEMPLATE = """Ticket: {ticket_id}
Topic: {topic}
Message: {message}

Write a reply to this student in under 120 words."""  # {name} marks a placeholder
```

What you see: The editor shows the template. Three quote marks `"""` start a string that can run over several lines. Each `{...}` in the template is a placeholder. `{name}` here means any name in braces. Nothing runs yet.

![Create the template file, step 2](images/create-the-template-file-2.png)

**Step 3.** Below the template, leave two empty lines. Then add the `fill` function:

File: `app/prompts.py`

```python
def fill(template, ticket):
    return template.format(  # put the ticket's values into the placeholders
        ticket_id=ticket["id"], topic=ticket["topic"], message=ticket["message"]
    )
```

What you see: The editor shows the new function. `fill` takes a template and a ticket, and returns the filled text. Save the file.

![Create the template file, step 3](images/create-the-template-file-3.png)

### Use the template in the drafter

**Step 1.** In the editor, open `app/drafter.py`.

What you see: The file shows `INSTRUCTIONS`, `draft_reply` and the `if __name__` lines from chapter 4.

![Use the template in the drafter, step 1](images/use-the-template-in-the-drafter-1.png)

**Step 2.** Below the line `from loaders import load_text, load_ticket`, add this line:

File: `app/drafter.py`

```python
from prompts import DRAFT_TEMPLATE, fill
```

What you see: The imports now include the template and `fill`.

![Use the template in the drafter, step 2](images/use-the-template-in-the-drafter-2.png)

**Step 3.** In `draft_reply`, select the whole line that starts with `{"role": "user"`.

What you see: The user message line, with its f-string, is highlighted.

![Use the template in the drafter, step 3](images/use-the-template-in-the-drafter-3.png)

**Step 4.** Paste this line in its place:

File: `app/drafter.py`

```python
        {"role": "user", "content": fill(DRAFT_TEMPLATE, ticket)},  # the template, filled in
```

What you see: The user message now comes from the template. The f-string is gone. Save the file.

![Use the template in the drafter, step 4](images/use-the-template-in-the-drafter-4.png)

- If you see `API_KEY is missing. Copy .env.example to .env, then paste your key after API_KEY=`, your Codespace has no `.env` file. A Codespace is the computer in your browser where the kit runs. Do the key steps from chapter 1 again.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The 503 is an HTTP (HyperText Transfer Protocol) status code: a number the server sends back about your request. The app already tried 3 times. Wait a minute and run the command again.

### Test run

In the terminal, run the drafter:

```bash
python app/drafter.py
```

```text
[stop] input tokens: 357, output tokens: 123
Dear Student,

Thank you for contacting the Greenhill College help desk. We have received your query regarding the double payment of your hostel fee. 

To help us investigate this payment problem, please provide your 12-digit UPI transaction ID (UTR) and the payment date. 

Regarding your request for a refund, please note that only the Accounts office can approve refunds, and an approved refund takes up to 15 working days to process. 

Our staff will review your details and get back to you within 1 working day.

Best regards,  
Greenhill College Help Desk
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch05/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch05/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
