# Chapter 18: Identify replies that depend on company policy

These are the steps from the “Build it: flag the tickets that need a policy passage” section of chapter 18 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 8 of the 8 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: flag the tickets that need a policy passage

You add two keys to the reply format and two fields to the Pydantic model. Then the pipeline gives policy tickets a new status, Needs a policy passage.

### Ask the model to flag policy tickets

**Step 1.** In the editor, open `app/structured.py`.

What you see: The editor shows the `FORMAT` string with 4 keys.

![Ask the model to flag policy tickets, step 1](images/ask-the-model-to-flag-policy-tickets-1.png)

**Step 2.** Find the last line of `FORMAT`, the line that starts `"draft_reply": the reply to the student`. Replace that one line with these 3 lines:

File: `app/structured.py`

```python
"draft_reply": the reply to the student, under 120 words
"needs_policy": true if a correct reply needs a Greenhill rule that the reply policy doesn't give, such as a date, a time, a fee or an exam rule
"policy_topic": one of "scholarship dates", "answer-sheet viewing", "hostel late entry", "fee refund", or null"""
```

What you see: `FORMAT` now ends with `needs_policy` and `policy_topic`. The closing `"""` sits at the end of the new last line. Nothing runs yet.

![Ask the model to flag policy tickets, step 2](images/ask-the-model-to-flag-policy-tickets-2.png)

### Add the two fields to the Pydantic model

**Step 1.** In the editor, open `app/schema.py`.

What you see: The editor shows the `TicketReply` class with 4 fields.

![Add the two fields to the Pydantic model, step 1](images/add-the-two-fields-to-the-pydantic-model-1.png)

**Step 2.** Replace the line `from typing import Literal` with this line:

File: `app/schema.py`

```python
from typing import Literal, Optional
```

What you see: The first line now also imports `Optional`. Nothing runs yet.

![Add the two fields to the Pydantic model, step 2](images/add-the-two-fields-to-the-pydantic-model-2.png)

**Step 3.** Below the line `draft_reply: str = Field(min_length=1)`, add these two lines:

File: `app/schema.py`

```python
    needs_policy: bool  # True if the reply depends on a rule the policy doesn't give
    policy_topic: Optional[Literal["scholarship dates", "answer-sheet viewing", "hostel late entry", "fee refund"]] = None
```

What you see: The class has 6 fields. `Optional[...] = None` means `policy_topic` can be empty. `None` is Python’s word for “no value”.

![Add the two fields to the Pydantic model, step 3](images/add-the-two-fields-to-the-pydantic-model-3.png)

### Give policy tickets their own status

**Step 1.** In the editor, open `app/pipeline.py`.

What you see: The editor shows the `run` function from chapter 17.

![Give policy tickets their own status, step 1](images/give-policy-tickets-their-own-status-1.png)

**Step 2.** Below the line that starts `status, problems = review(result)`, add these two lines:

File: `app/pipeline.py`

```python
    if status == "Waiting for approval" and reply.needs_policy:
        status = "Needs a policy passage"  # the draft may contain an unsupported claim
```

What you see: The editor shows the two new lines under the `review` line. Nothing runs yet.

![Give policy tickets their own status, step 2](images/give-policy-tickets-their-own-status-2.png)

- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The 503 is an HTTP (Hypertext Transfer Protocol) status code, a number the server sends with its answer. The app already tried 3 times, so wait a minute and run the command again.

### Test run

In the terminal, run the pipeline on the 3 policy tickets and GH-1041. On the recorded run, GH-1044, GH-1048 and GH-1052 get Needs a policy passage.

```bash
python app/pipeline.py GH-1044 GH-1048 GH-1052 GH-1041
```

```text
{
  "category": "Scholarship",
  "urgent": false,
  "summary": "The student cannot submit their scholarship form and asks for the deadline.",
  "draft_reply": "Hello, thank you for reaching out to the Greenhill College help desk. We have received your query regarding the scholarship form submission. A staff member from the Scholarship cell will review your request and get back to you within 1 working day.",
  "needs_policy": true,
  "policy_topic": "scholarship dates",
  "id": "GH-1044",
  "status": "Needs a policy passage",
  "problems": []
}
{
  "category": "Exams",
  "urgent": false,
  "summary": "Student is requesting to view their answer sheet for the November maths exam.",
  "draft_reply": "Hello, thank you for contacting the Greenhill College help desk. We have received your request regarding your November maths exam answer sheet. A representative from the Exam cell will review your request and get back to you within 1 working day.",
  "needs_policy": true,
  "policy_topic": "answer-sheet viewing",
  "id": "GH-1048",
  "status": "Needs a policy passage",
  "problems": []
}
{
  "category": "Hostel",
  "urgent": false,
  "summary": "The student is asking about the Saturday hostel gate closing time due to their internship.",
  "draft_reply": "Thank you for reaching out to the Greenhill Hostel office. We have received your query regarding the Saturday hostel gate closing time. A staff member from the Hostel office will review your request and reply to you within 1 working day.",
  "needs_policy": true,
  "policy_topic": "hostel late entry",
  "id": "GH-1052",
  "status": "Needs a policy passage",
  "problems": []
}
{
  "category": "Fees",
  "urgent": false,
  "summary": "Student requests a refund for a duplicate hostel fee payment made via UPI.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We will respond to your request within 1 working day. Regarding your payment problem, please provide your 12-digit UPI transaction ID (UTR) and the payment date so we can investigate the duplicate charge. Please note that only the Accounts office approves refunds, and a refund takes up to 15 working days after approval.",
  "needs_policy": false,
  "policy_topic": "fee refund",
  "id": "GH-1041",
  "status": "Waiting for approval",
  "problems": []
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch18/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch18/. .
```

The command replaces your files in `app/`, `data/` and `tests/` with the files as they stand after this chapter.
