# Chapter 15: Remove personal data before you send a request

These are the steps from the “Build it: mask personal data before the model sees it” section of chapter 15 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 8 of the 8 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: mask personal data before the model sees it

You create `app/mask.py` and call it at the start of the pipeline. Save each file after you edit it.

### Create the masking file

**Step 1.** In the file list on the left, right-click `app`, click New File, type `mask.py`, then press Enter.

What you see: The editor opens an empty file. The grey hint on line 1 goes away when you paste.

![Create the masking file, step 1](images/create-the-masking-file-1.png)

**Step 2.** Add these lines to `app/mask.py`:

File: `app/mask.py`

```python
import re

from loaders import load_ticket

PATTERNS = [  # (a regular expression, the label that replaces what it finds)
    (r"[\w.+-]+@[\w.-]+\w", "[EMAIL]"),  # name@domain.com, without the full stop after it
    (r"(?<!\d)\d{4}[ -]?\d{4}[ -]?\d{4}(?!\d)", "[UTR]"),  # 12 digits, spaces allowed
    (r"(\+91[ -]?)?(?<!\d)[6-9]\d{4}[ -]?\d{5}(?!\d)", "[PHONE]"),  # Indian mobile number
]
```

What you see: The file has three patterns, each with the label that replaces it. Nothing runs yet.

![Create the masking file, step 2](images/create-the-masking-file-2.png)

**Step 3.** Leave two blank lines. Then add these lines at the end of the file:

File: `app/mask.py`

```python
def mask(text):
    for pattern, label in PATTERNS:
        text = re.sub(pattern, label, text)  # replace every match with the label
    return text


if __name__ == "__main__":
    print(mask(load_ticket("GH-1050")["message"]))
    print(mask("My UTR is 3021 4587 9912 and I paid on 2 August. Phone +91 91234 56780."))
```

What you see: `mask` runs each pattern over the text in turn. Nothing runs yet.

![Create the masking file, step 3](images/create-the-masking-file-3.png)

**Step 4.** In the terminal, run:

```bash
python app/mask.py
```

What you see: The terminal prints two lines. The phone number, email and UTR are now labels. It makes no model call, so it prints at once.

```text
My library portal login is locked. Please call me on [PHONE] or write to [EMAIL].
My UTR is [UTR] and I paid on 2 August. Phone [PHONE].
```

_Recorded on 3 December 2026. This step makes no model call, so your output matches._

![Create the masking file, step 4](images/create-the-masking-file-4.png)

### Mask the message in the pipeline

**Step 1.** In the editor, open `app/pipeline.py`.

What you see: The editor shows the imports and the `run` function.

![Mask the message in the pipeline, step 1](images/mask-the-message-in-the-pipeline-1.png)

**Step 2.** Below the line `from loaders import load_ticket, load_tickets`, add this line:

File: `app/pipeline.py`

```python
from mask import mask
```

What you see: The pipeline can now call `mask`. Nothing runs yet.

![Mask the message in the pipeline, step 2](images/mask-the-message-in-the-pipeline-2.png)

**Step 3.** In `run`, replace the three lines from `label = classify(ticket)  # step 1: pick the category` to `ticket["topic"] = label  # chaining: step 1's answer goes into step 2's prompt` with these four lines:

File: `app/pipeline.py`

```python
    ticket = dict(ticket)  # a copy, so the original ticket stays as it was
    ticket["message"] = mask(ticket["message"])  # rule 7: no phone, email or UTR leaves the app
    label = classify(ticket)  # step 1: pick the category
    ticket["topic"] = label  # chaining: step 1's answer goes into step 2's prompt
```

What you see: `run` now copies the ticket first and masks the copy’s message. Then `classify`, the labelling step from chapter 6, gets the masked text. Nothing runs yet.

![Mask the message in the pipeline, step 3](images/mask-the-message-in-the-pipeline-3.png)

- If you see `IndentationError: unexpected indent`, check that the four new lines in `run` start with exactly 4 spaces.
- If you see `NameError: name 'mask' is not defined`, add `from mask import mask` below the `loaders` import.
- If you see `ModuleNotFoundError: No module named 'mask'`, check that you saved the file as `app/mask.py`.

### Test run

In the terminal, run GH-1050 through the pipeline:

```bash
python app/pipeline.py GH-1050
```

```text
{
  "category": "IT account",
  "urgent": false,
  "summary": "Student's library portal login is locked and needs assistance.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. You will receive a reply within 1 working day from IT support regarding your locked library portal login. If you need to reset a forgotten password, please visit our self-service page at https://id.greenhill.example.edu/reset. Please note that the help desk never asks for your password or OTP. A staff member of the right office approves every reply before it is sent.",
  "id": "GH-1050",
  "status": "Waiting for approval",
  "problems": []
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

The output shows the draft, not what the model got. The model got `[PHONE]` and `[EMAIL]` in place of the phone number and email. To see that masked text, run `python app/mask.py` again.

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch15/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch15/. .
```

The command replaces your files in `app/`, `data/` and `tests/` with the files as they stand after this chapter.
