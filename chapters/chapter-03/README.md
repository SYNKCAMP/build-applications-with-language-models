# Chapter 3: Read the response and count tokens

These are the steps from the “Build it: print the finish reason and token counts” section of chapter 3 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 5 of the 5 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: print the finish reason and token counts

You change `draft_reply` so it prints the finish reason and the token counts before it returns the reply. You also give it a `max_tokens` limit.

### Change `draft_reply` in `app/drafter.py`

**Step 1.** In the editor, open `app/drafter.py`.

What you see: The file shows `INSTRUCTIONS`, `draft_reply` and the `if __name__` lines from chapter 2.

![Change draft_reply in app/drafter.py, step 1](images/change-draft-reply-in-app-drafter-py-1.png)

**Step 2.** Select every line from `def draft_reply(ticket):` down to `return response.choices[0].message.content`.

What you see: The 7 lines of `draft_reply` are highlighted.

![Change draft_reply in app/drafter.py, step 2](images/change-draft-reply-in-app-drafter-py-2.png)

**Step 3.** Paste these lines in their place:

File: `app/drafter.py`

```python
def draft_reply(ticket, max_tokens=400):
    messages = [
        {"role": "system", "content": INSTRUCTIONS},  # how the model should behave
        {"role": "user", "content": f"Topic: {ticket['topic']}\nMessage: {ticket['message']}"},
    ]
    response = client.chat.completions.create(
        model=MODEL, messages=messages, max_tokens=max_tokens  # stop after this many output tokens
    )
    choice = response.choices[0]
    usage = response.usage  # token counts for this request
    print(f"[{choice.finish_reason}] input tokens: {usage.prompt_tokens}, output tokens: {usage.completion_tokens}")
    return choice.message.content
```

What you see: The function now has a `max_tokens` argument with the value 400. `response.usage` holds the token counts. The function prints one line with the finish reason and both counts, then returns the text.

![Change draft_reply in app/drafter.py, step 3](images/change-draft-reply-in-app-drafter-py-3.png)

**Step 4.** Save the file.

What you see: In a Codespace, the tab never shows a dot, because the Codespace saves as you type. In VS Code on your own computer, the dot on the tab goes away. Nothing runs yet.

![Change draft_reply in app/drafter.py, step 4](images/change-draft-reply-in-app-drafter-py-4.png)

- If you see `TypeError: 'ChatCompletion' object is not subscriptable`, read the response with dots, as in `response.choices[0]`, not with names in square brackets.

### Test run

In the terminal, draft GH-1041 again:

```bash
python app/drafter.py
```

```text
[stop] input tokens: 333, output tokens: 107
Dear Student,

Thank you for contacting the Greenhill College help desk. We will get back to you within 1 working day.

Regarding your payment issue, please provide the 12-digit UPI transaction ID (UTR) and the exact payment date so we can look into the duplicate payment. 

Please note that only the Accounts office can approve refunds, and approved refunds take up to 15 working days to process. The help desk never approves refunds directly.

Best regards,  
Greenhill College Help Desk
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch03/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch03/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
