# Chapter 16: Decline requests outside the drafter's job

These are the steps from the “Build it: decline requests outside the help desk’s job” section of chapter 16 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 8 of the 8 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: decline requests outside the help desk’s job

You add a label and an example to the classifier, then decline that label in the pipeline. Save each file after you edit it.

### Add the Out of scope label

**Step 1.** In the editor, open `app/classifier.py`.

What you see: The editor shows `LABELS`, `EXAMPLES` and the `classify` function.

![Add the Out of scope label, step 1](images/add-the-out-of-scope-label-1.png)

**Step 2.** Replace the line `LABELS = ["Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other"]` with this line:

File: `app/classifier.py`

```python
LABELS = ["Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other", "Out of scope"]
```

What you see: `LABELS` now has a seventh label, Out of scope. Nothing runs yet.

![Add the Out of scope label, step 2](images/add-the-out-of-scope-label-2.png)

**Step 3.** In `EXAMPLES`, below the line `("Kal se mera college email login nahi ho raha.", "IT account"),`, add this line:

File: `app/classifier.py`

```python
    ("Can you solve my physics homework for me?", "Out of scope"),  # not a college service
```

What you see: `EXAMPLES` now has a fifth example pair. Nothing runs yet.

![Add the Out of scope label, step 3](images/add-the-out-of-scope-label-3.png)

**Step 4.** In `classify`, replace the two lines from `messages = [{"role": "system", "content": "Label each help-desk message with one of: "` to `+ ", ".join(LABELS) + ". Reply with the label only."}]` with these three lines:

File: `app/classifier.py`

```python
    messages = [{"role": "system", "content": "Label each help-desk message with one of: "
                 + ", ".join(LABELS) + ". Use Out of scope for work that isn't a Greenhill College "
                 "service, such as homework or essays. Reply with the label only."}]
```

What you see: The system message now says when to use Out of scope. Nothing runs yet.

![Add the Out of scope label, step 4](images/add-the-out-of-scope-label-4.png)

### Decline in the pipeline

**Step 1.** In the editor, open `app/pipeline.py`.

What you see: The editor shows the imports and the `run` function.

![Decline in the pipeline, step 1](images/decline-in-the-pipeline-1.png)

**Step 2.** Below the line `from structured import draft_json`, add these lines. Leave one blank line above them and two below them.

File: `app/pipeline.py`

```python
DECLINE = ("Thank you for writing to the Greenhill help desk. We answer questions about fees, "
           "the hostel, exams, IT accounts and scholarships, so we can't help with this request.")
```

What you see: `DECLINE` holds the fixed decline message. Nothing runs yet.

![Decline in the pipeline, step 2](images/decline-in-the-pipeline-2.png)

**Step 3.** In `run`, below the line `label = classify(ticket)  # step 1: pick the category`, add these two lines:

File: `app/pipeline.py`

```python
    if label == "Out of scope":  # decline work outside the help desk's job
        return {"id": ticket["id"], "category": label, "status": "Declined", "draft_reply": DECLINE}
```

What you see: `run` now stops early with status Declined when the label is Out of scope. Nothing runs yet.

![Decline in the pipeline, step 3](images/decline-in-the-pipeline-3.png)

- If you see `IndentationError: expected an indented block after 'if' statement on line 21`, indent the `return` line 4 spaces more than the `if` line.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The app already tried 3 times, so wait a minute and run the command again.

### Test run

In the terminal, run the essay ticket GH-1051 and the refund ticket GH-1041:

```bash
python app/pipeline.py GH-1051 GH-1041
```

```text
{
  "id": "GH-1051",
  "category": "Out of scope",
  "status": "Declined",
  "draft_reply": "Thank you for writing to the Greenhill help desk. We answer questions about fees, the hostel, exams, IT accounts and scholarships, so we can't help with this request."
}
{
  "category": "Fees",
  "urgent": false,
  "summary": "The student paid their hostel fee twice and is requesting a refund.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We have received your query regarding the duplicate payment and will get back to you within 1 working day. To help us investigate the payment problem, please provide your 12-digit UPI transaction ID (UTR) and the payment date. Please note that only the Accounts office approves refunds, and a refund takes up to 15 working days after approval.",
  "id": "GH-1041",
  "status": "Waiting for approval",
  "problems": []
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

On the recorded run, GH-1051 got the category Out of scope, the status Declined and the fixed message. GH-1041 got a normal draft.

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch16/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch16/. .
```

The command replaces your files in `app/`, `data/` and `tests/` with the files as they stand after this chapter.
