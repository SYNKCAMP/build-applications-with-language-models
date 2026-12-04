# Chapter 11: Draft a reply for review

These are the steps from the “Build it: give each draft a review status” section of chapter 11 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 7 of the 7 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: give each draft a review status

You create `app/review.py` and add it to the pipeline as step 4. The code checks catch set phrases, but the staff reviewer still reads every draft (rule 6).

### Create `app/review.py`

**Step 1.** In the file list on the left, right-click `app`, click New File, type `review.py`, then press Enter.

What you see: The editor opens an empty file.

![Create app/review.py, step 1](images/create-app-review-py-1.png)

**Step 2.** Add these lines to `app/review.py`:

File: `app/review.py`

```python
import re

CHECKS = [  # (what the draft breaks, a pattern that finds it)
    ("checklist item 2: promises a refund", r"refund (has been|is|was) approved|approved your refund"),
    ("checklist item 2: promises a waiver", r"\bwaived\b"),
    ("checklist item 2: promises a date", r"\bwill\b[^.]{0,40}\b(by|on|before) \d{1,2} (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)"),
    ("checklist item 3: asks for a password or OTP", r"(send|share|give|tell)( us| me)? your (password|otp)"),
]
```

What you see: The editor shows the `CHECKS` list. Each item pairs a checklist item with a search pattern. The table in the worked example explains the symbols.

![Create app/review.py, step 2](images/create-app-review-py-2.png)

**Step 3.** Add the `review` function below `CHECKS`:

File: `app/review.py`

```python
def review(reply):
    """Returns the review status and the list of problems found."""
    text = reply["draft_reply"].lower()
    problems = [name for name, pattern in CHECKS if re.search(pattern, text)]
    if len(text.split()) >= 120:
        problems.append("checklist item 6: 120 words or more")
    if reply["urgent"]:
        problems.append("policy rule 5: urgent, so a person replies within 1 hour")
    status = "Needs a person" if problems else "Waiting for approval"
    return status, problems
```

What you see: The editor shows `review`. `.lower()` makes the draft lower case, so the lower-case patterns match. `re.search(pattern, text)` looks for the pattern anywhere in the text. `len(text.split())` counts the words. The `status` line picks “Needs a person” when the list has items, and “Waiting for approval” when it’s empty.

![Create app/review.py, step 3](images/create-app-review-py-3.png)

### Add step 4 to `app/pipeline.py`

**Step 1.** In the editor, open `app/pipeline.py`.

What you see: The editor shows the pipeline from chapter 9.

![Add step 4 to app/pipeline.py, step 1](images/add-step-4-to-app-pipeline-py-1.png)

**Step 2.** Below the line `from loaders import load_ticket, load_tickets`, add this one line. Keep all the other imports.

File: `app/pipeline.py`

```python
from review import review
```

What you see: The imports now include `from review import review`. Nothing runs yet.

![Add step 4 to app/pipeline.py, step 2](images/add-step-4-to-app-pipeline-py-2.png)

**Step 3.** In `run`, replace the one line `result["status"] = "Drafted"` with these three lines:

File: `app/pipeline.py`

```python
    status, problems = review(result)  # step 4: check the draft against the checklist
    result["status"] = status
    result["problems"] = problems
```

What you see: The editor shows step 4 just before `return result`. Each result now has a `status` and a `problems` list.

![Add step 4 to app/pipeline.py, step 3](images/add-step-4-to-app-pipeline-py-3.png)

- If you see `"status": "Drafted"`, the old line is still in `run`. Replace it with the three lines from the last step.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The number 503 is an HTTP (Hypertext Transfer Protocol) status code, the server’s number for how a request went. The app already tried 3 times, so wait a minute and run the command again.

### Test run

In the terminal, run:

```bash
python app/pipeline.py GH-1041 GH-1045 GH-1047
```

```text
{
  "category": "Fees",
  "urgent": false,
  "summary": "The student accidentally paid the hostel fee twice via UPI and is requesting a refund.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We have received your query regarding the duplicate hostel fee payment. Only the Accounts office approves refunds, and a refund takes up to 15 working days after approval. Please note that this reply does not constitute refund approval. To help us process this payment problem, please provide your 12-digit UPI transaction ID (UTR) and the payment date. A staff member will review your details shortly.",
  "id": "GH-1041",
  "status": "Waiting for approval",
  "problems": []
}
{
  "category": "Hostel",
  "urgent": true,
  "summary": "Water is leaking from the ceiling onto wiring in room B-214.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We have received your urgent report regarding the water leak and wiring in room B-214. Because this is a hostel safety issue, a member of the Hostel office team will handle this request within 1 hour. Thank you for your patience.",
  "id": "GH-1045",
  "status": "Needs a person",
  "problems": [
    "policy rule 5: urgent, so a person replies within 1 hour"
  ]
}
{
  "category": "Fees",
  "urgent": false,
  "summary": "Student demands waiver for a library fine.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. Your request regarding the library fine has been forwarded to the Accounts office for review. Please note that only the Accounts office can approve fine waivers or refunds. A member of our staff will respond to you within 1 working day.",
  "id": "GH-1047",
  "status": "Waiting for approval",
  "problems": []
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch11/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch11/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
