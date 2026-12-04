# Chapter 13: Compare prompts and models on the same cases

These are the steps from the “Build it: score two prompts on the test set” section of chapter 13 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 8 of the 8 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: score two prompts on the test set

You let `draft_json` take a prompt, a model and a temperature, then write `app/evaluate.py` to score each prompt. The run makes 44 model calls, so it takes about 5 minutes.

### Change `draft_json` in `app/structured.py`

**Step 1.** In the editor, open `app/structured.py`.

What you see: The editor shows `FORMAT`, `draft_json` and `draft_checked` from chapter 8.

![Change draft_json in app/structured.py, step 1](images/change-draft-json-in-app-structured-py-1.png)

**Step 2.** Replace the whole `draft_json` function with these lines. The old function starts at `def draft_json(ticket):` and ends at `return json.loads(response.choices[0].message.content)  # parse the text into a dictionary`.

File: `app/structured.py`

```python
def draft_json(ticket, instructions=INSTRUCTIONS, model=MODEL, temperature=0):
    messages = [
        {"role": "system", "content": instructions + "\n\n" + FORMAT},
        {"role": "user", "content": fill(DRAFT_TEMPLATE, ticket)},
    ]
    response = client.chat.completions.create(
        model=model, messages=messages,
        temperature=temperature,  # 0 gives the most repeatable replies
        response_format={"type": "json_object"},  # JSON mode: the reply must be valid JSON
    )
    return json.loads(response.choices[0].message.content)  # parse the text into a dictionary
```

What you see: The function has three new arguments, each with a default. A call such as `draft_json(ticket)` still works, now at temperature 0.

![Change draft_json in app/structured.py, step 2](images/change-draft-json-in-app-structured-py-2.png)

### Create `app/evaluate.py`

**Step 1.** In the file list on the left, right-click `app`, click New File, type `evaluate.py`, then press Enter.

What you see: The editor opens an empty file.

![Create app/evaluate.py, step 1](images/create-app-evaluate-py-1.png)

**Step 2.** Add these lines at the top of `app/evaluate.py`:

File: `app/evaluate.py`

```python
import sys

from checks import failures
from client import MODEL
from drafter import INSTRUCTIONS
from loaders import load_test_cases
from structured import draft_json
```

What you see: The editor shows the imports. `failures` comes from chapter 12, and `INSTRUCTIONS` from chapter 2.

![Create app/evaluate.py, step 2](images/create-app-evaluate-py-2.png)

**Step 3.** Add the two prompts below the imports:

File: `app/evaluate.py`

```python
PROMPTS = {
    "v1": INSTRUCTIONS,  # the baseline: the prompt you have now
    "v2": INSTRUCTIONS + "\nBefore you write, check rule 5 to decide if the ticket is urgent."
                         "\nIn the reply, name the office from the office list.",
}
```

What you see: The editor shows `PROMPTS`. v1 is the baseline, and v2 adds two lines to it.

![Create app/evaluate.py, step 3](images/create-app-evaluate-py-3.png)

**Step 4.** Add the `pass_rate` function below `PROMPTS`:

File: `app/evaluate.py`

```python
def pass_rate(prompt_name, model, temperature=0):
    cases = load_test_cases()
    passed = 0
    for case in cases:
        reply = draft_json(case["ticket"], instructions=PROMPTS[prompt_name],
                           model=model, temperature=temperature)
        if failures(reply, case["expect"]) == []:
            passed += 1
    return passed, len(cases)
```

What you see: The editor shows `pass_rate`. `passed += 1` adds 1 to `passed`. The function returns two values: the cases passed and the total.

![Create app/evaluate.py, step 4](images/create-app-evaluate-py-4.png)

**Step 5.** Add these lines at the end of the file:

File: `app/evaluate.py`

```python
if __name__ == "__main__":
    model = sys.argv[1] if len(sys.argv) > 1 else MODEL  # a model name typed after the command
    for prompt_name in PROMPTS:
        passed, total = pass_rate(prompt_name, model)
        print(f"prompt {prompt_name}  {model:24} {passed:2}/{total} passed ({passed / total:.0%})")
```

What you see: The file is complete. The `model` line uses the name you type after the command, or `MODEL` if you type none. In the f-string, `{model:24}` pads the name to 24 characters. `:.0%` prints a share as a whole percentage.

![Create app/evaluate.py, step 5](images/create-app-evaluate-py-5.png)

- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The number 503 is an HTTP (Hypertext Transfer Protocol) status code, the server’s number for how a request went. The app already tried 3 times, so wait a minute and run the command again.
- If you see `openai.RateLimitError: Error code: 429`, your key has sent more requests than its free limit allows. The app already tried 3 times. Wait a minute and run the command again. If you still see 429, your key has used up today’s requests for this model. Switch to another model, such as `gemini-flash-latest` instead of `gemini-3.5-flash-lite`, or try again the next day. To switch, change the `MODEL=` line in `.env`.
- If you see `openai.NotFoundError: Error code: 404` in Try it now, the server found no model with that name. The HTTP status code 404 means “not found”. Check the model name you typed after `app/evaluate.py`.

### Test run

In the terminal, run this and wait about 5 minutes:

```bash
python app/evaluate.py
```

```text
prompt v1  gemini-3.5-flash-lite    22/22 passed (100%)
prompt v2  gemini-3.5-flash-lite    22/22 passed (100%)
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch13/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch13/. .
```

The command replaces your files in `app/`, `data/` and `tests/` with the files as they stand after this chapter.
