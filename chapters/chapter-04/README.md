# Chapter 4: Choose a model for quality, speed, and cost

These are the steps from the “Build it: compare three models on the same tickets” section of chapter 4 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 10 of the 10 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: compare three models on the same tickets

You add a `model` argument to `draft_reply`. Then you write `app/compare_models.py`, which times three models on three tickets and saves the replies.

### Let `draft_reply` take a model name

**Step 1.** In the editor, open `app/drafter.py`.

What you see: The file shows the chapter 3 `draft_reply`, with `max_tokens=400`.

![Let draft_reply take a model name, step 1](images/let-draft-reply-take-a-model-name-1.png)

**Step 2.** Select every line from `def draft_reply(ticket, max_tokens=400):` down to `return choice.message.content`.

What you see: The 12 lines of `draft_reply` are highlighted.

![Let draft_reply take a model name, step 2](images/let-draft-reply-take-a-model-name-2.png)

**Step 3.** Paste these lines in their place:

File: `app/drafter.py`

```python
def draft_reply(ticket, max_tokens=400, model=MODEL):
    messages = [
        {"role": "system", "content": INSTRUCTIONS},  # how the model should behave
        {"role": "user", "content": f"Topic: {ticket['topic']}\nMessage: {ticket['message']}"},
    ]
    response = client.chat.completions.create(
        model=model, messages=messages, max_tokens=max_tokens  # stop after this many output tokens
    )
    choice = response.choices[0]
    usage = response.usage  # token counts for this request
    print(f"[{choice.finish_reason}] input tokens: {usage.prompt_tokens}, output tokens: {usage.completion_tokens}")
    return choice.message.content
```

What you see: Two lines changed. The `def` line adds `model=MODEL`. The request now sends `model=model`.

![Let draft_reply take a model name, step 3](images/let-draft-reply-take-a-model-name-3.png)

**Step 4.** Save the file.

What you see: In a Codespace, the tab never shows a dot, because the Codespace saves as you type. In VS Code on your own computer, the dot on the tab goes away. Nothing runs yet.

![Let draft_reply take a model name, step 4](images/let-draft-reply-take-a-model-name-4.png)

### Create `app/compare_models.py`

**Step 1.** In the file list on the left, right-click `app`, click New File, type `compare_models.py`, then press Enter.

What you see: An empty file named `compare_models.py` opens in the editor.

![Create app/compare_models.py, step 1](images/create-app-compare-models-py-1.png)

**Step 2.** Paste these lines into the empty file:

File: `app/compare_models.py`

```python
import time
from pathlib import Path

from client import PAUSE_SECONDS
from drafter import draft_reply
from loaders import load_ticket

MODELS = ["gemini-3.5-flash-lite", "gemini-3-flash-preview", "gemma-4-31b-it"]  # Groq: see the chapter
TICKETS = ["GH-1041", "GH-1043", "GH-1045"]
```

What you see: The editor shows the imports, 3 model names and 3 ticket IDs. `time` reads the clock. `Path` works with folders and files. Groq is another provider the kit can use. With a Groq key, put `llama-3.1-8b-instant` and other models from your Groq account in `MODELS`. This course has no recorded Groq run.

![Create app/compare_models.py, step 2](images/create-app-compare-models-py-2.png)

**Step 3.** Below the line that starts with `TICKETS =`, leave one empty line. Then add these lines:

File: `app/compare_models.py`

```python
Path("outputs").mkdir(exist_ok=True)  # a folder for the saved replies
with open("outputs/compare_models.md", "w", encoding="utf-8") as report:
    for model in MODELS:
        for ticket_id in TICKETS:
            time.sleep(PAUSE_SECONDS)  # wait first, so the pause in client.py isn't timed
            start = time.perf_counter()  # the clock before the request
            try:
                reply = draft_reply(load_ticket(ticket_id), model=model)
            except Exception as error:  # a model can be busy (503) or missing (404)
                print(f"{model:24} {ticket_id}  error: {error}")
                continue  # go on with the next ticket
```

What you see: `mkdir(exist_ok=True)` creates the `outputs` folder if it isn’t there yet. The loop drafts each ticket on each model. `time.sleep` waits before each request. `except Exception as error` catches any error the request raises. `continue` skips to the next ticket. `client.py` pauses only when the last call was less than `PAUSE_SECONDS` ago. The script waits first, so that pause stays outside the timed part.

![Create app/compare_models.py, step 3](images/create-app-compare-models-py-3.png)

**Step 4.** Below the line `continue  # go on with the next ticket`, add these lines. Press Enter at the end of that line. Press Backspace until the cursor is at the far left, then paste. The code already has its own spaces.

File: `app/compare_models.py`

```python
            seconds = time.perf_counter() - start  # how long the reply took
            print(f"{model:24} {ticket_id}  {seconds:5.1f} s  {len(reply.split()):3} words")
            report.write(f"## {model} · {ticket_id} · {seconds:.1f} s\n\n{reply}\n\n")
print("Replies saved in outputs/compare_models.md")
```

What you see: `len(reply.split())` counts the words in the reply. `{model:24}` pads the name to 24 characters, so the columns line up. `{seconds:5.1f}` shows the seconds with one decimal place.

![Create app/compare_models.py, step 4](images/create-app-compare-models-py-4.png)

**Step 5.** Save the file.

What you see: In a Codespace, the tab never shows a dot, because the Codespace saves as you type. In VS Code on your own computer, the dot on the tab goes away. Nothing runs yet.

![Create app/compare_models.py, step 5](images/create-app-compare-models-py-5.png)

- If you see `error: Error code: 503` in a row, that model was busy after 3 tries. The script goes on with the next ticket. Run it again later to fill the gap.
- If you see `error: Request timed out.` in a row, that model took longer than 60 seconds. The script goes on with the next ticket.

### Test run

In the terminal, run the comparison. It takes about 5 minutes. When it finishes, `outputs/compare_models.md` holds the replies.

```bash
python app/compare_models.py
```

```text
[stop] input tokens: 333, output tokens: 101
gemini-3.5-flash-lite    GH-1041    2.5 s   73 words
[stop] input tokens: 321, output tokens: 83
gemini-3.5-flash-lite    GH-1043   10.6 s   51 words
[stop] input tokens: 319, output tokens: 76
gemini-3.5-flash-lite    GH-1045   11.6 s   57 words
[length] input tokens: 333, output tokens: 16
gemini-3-flash-preview   GH-1041   36.4 s   12 words
[length] input tokens: 321, output tokens: 11
gemini-3-flash-preview   GH-1043   22.1 s    9 words
[length] input tokens: 319, output tokens: 15
gemini-3-flash-preview   GH-1045   18.6 s   12 words
gemma-4-31b-it           GH-1041  error: Request timed out.
gemma-4-31b-it           GH-1043  error: Error code: 503
[length] input tokens: 319, output tokens: 21
gemma-4-31b-it           GH-1045   55.6 s  243 words
Replies saved in outputs/compare_models.md
```

_Recorded on three models on 3 December 2026. Your wording will differ._

A model can report a wrong token count. On the recorded run, `gemma-4-31b-it` reported 21 output tokens for a reply of 243 words. Count the words as well.

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch04/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch04/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
