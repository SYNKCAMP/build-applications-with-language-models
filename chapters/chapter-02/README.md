# Chapter 2: Send instructions and a ticket as input

These are the steps from the “Build it: send the policy as a system message” section of chapter 2 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 6 of the 6 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: send the policy as a system message

You create `app/drafter.py`. It sends the reply policy as the system message and one ticket as the user message.

### Create `app/drafter.py`

**Step 1.** In the file list on the left, right-click `app`, click New File, type `drafter.py`, then press Enter.

What you see: An empty file named `drafter.py` opens in the editor.

![Create app/drafter.py, step 1](images/create-app-drafter-py-1.png)

**Step 2.** Paste these lines into the empty file:

File: `app/drafter.py`

```python
from client import client, MODEL
from loaders import load_text, load_ticket

POLICY = load_text("reply_policy.md")  # the 7 rules every reply must follow

INSTRUCTIONS = (
    "You draft replies for the Greenhill College help desk.\n"
    "A staff member reads each draft before it is sent.\n"
    "Follow this reply policy:\n" + POLICY
)
```

What you see: The editor shows the imports, `POLICY` and `INSTRUCTIONS`. `load_text` reads `data/reply_policy.md`, so `POLICY` holds the 7 rules and the office list. Python joins the strings inside the round brackets into one string. The `+` adds the policy to the end. `\n` starts a new line. Nothing runs yet.

![Create app/drafter.py, step 2](images/create-app-drafter-py-2.png)

**Step 3.** Below the line `)` that closes `INSTRUCTIONS`, leave two empty lines. Then add this function:

File: `app/drafter.py`

```python
def draft_reply(ticket):
    messages = [
        {"role": "system", "content": INSTRUCTIONS},  # how the model should behave
        {"role": "user", "content": f"Topic: {ticket['topic']}\nMessage: {ticket['message']}"},
    ]
    response = client.chat.completions.create(model=MODEL, messages=messages)
    return response.choices[0].message.content
```

What you see: The editor shows `draft_reply`. It takes one ticket and returns the model’s reply text. The `f` before the user message fills in the topic and the message.

![Create app/drafter.py, step 3](images/create-app-drafter-py-3.png)

**Step 4.** Below the line `return response.choices[0].message.content`, leave two empty lines. Then add these lines:

File: `app/drafter.py`

```python
if __name__ == "__main__":  # runs only when you run this file
    print(draft_reply(load_ticket("GH-1041")))
```

What you see: The file is complete. These two lines run only when you run `drafter.py` itself, not when another file imports it.

![Create app/drafter.py, step 4](images/create-app-drafter-py-4.png)

**Step 5.** Save the file.

What you see: In a Codespace, the tab never shows a dot, because the Codespace saves as you type. In VS Code on your own computer, the dot on the tab goes away. Nothing runs yet.

![Create app/drafter.py, step 5](images/create-app-drafter-py-5.png)

- If you see `openai.InternalServerError: Error code: 503`, the model is busy. 503 is an HTTP (Hypertext Transfer Protocol) status code. The app already tried 3 times. Wait a minute and run the command again.

### Test run

In the terminal, draft a reply to GH-1041:

```bash
python app/drafter.py
```

```text
Dear Student,

Thank you for contacting the Greenhill College help desk. We will review your payment inquiry and get back to you within 1 working day.

Regarding your request for a refund, please note that only the Accounts office can approve refunds, which take up to 15 working days after approval. 

To help us investigate the duplicate payment, please reply with your 12-digit UPI transaction ID (UTR) and the exact payment date.

Best regards,  
Greenhill College Help Desk
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch02/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch02/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
