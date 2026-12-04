# Chapter 19: Test a reply with a supplied policy passage

These are the steps from the “Build it: draft from a supplied policy passage” section of chapter 19 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 11 of the 11 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: draft from a supplied policy passage

You create `app/grounded.py`, which drafts a reply from one passage and lists its citations. Then the pipeline redrafts every policy ticket from its passage. Each passage in `data/policy_passages/` starts with its ID. For example, `hostel_late_entry.md` starts with `[P3] Hostel late entry`.

### Create the grounded drafter

**Step 1.** In the editor, create a new file `app/grounded.py` with these lines at the top:

File: `app/grounded.py`

```python
import re

from client import client, MODEL
from drafter import INSTRUCTIONS
from loaders import load_text, load_ticket
from prompts import DRAFT_TEMPLATE, fill
```

What you see: The editor shows the imports. Nothing runs yet.

![Create the grounded drafter, step 1](images/create-the-grounded-drafter-1.png)

**Step 2.** Below the last import line, `from prompts import DRAFT_TEMPLATE, fill`, add the passage list and the grounding instructions:

File: `app/grounded.py`

```python
PASSAGES = {  # policy topic -> the file that holds its source passage
    "scholarship dates": "policy_passages/scholarship_dates.md",
    "answer-sheet viewing": "policy_passages/answer_sheet_viewing.md",
    "hostel late entry": "policy_passages/hostel_late_entry.md",
    "fee refund": "policy_passages/fee_refund.md",
}

GROUNDING = """Use only the source passage below for Greenhill rules, dates and times.
After each fact from the passage, cite its ID in square brackets, like [P3].
If the passage doesn't answer the question, say that the office will confirm. Don't guess."""
```

What you see: `PASSAGES` maps each of the 4 topics to its file in `data/policy_passages/`. Nothing runs yet.

![Create the grounded drafter, step 2](images/create-the-grounded-drafter-2.png)

**Step 3.** At the end of the file, add the `draft_with_passage` function:

File: `app/grounded.py`

```python
def draft_with_passage(ticket, topic):
    passage = load_text(PASSAGES[topic])
    messages = [
        {"role": "system", "content": INSTRUCTIONS + "\n\n" + GROUNDING + "\n\nSource passage:\n" + passage},
        {"role": "user", "content": fill(DRAFT_TEMPLATE, ticket)},
    ]
    response = client.chat.completions.create(model=MODEL, messages=messages, temperature=0)
    return response.choices[0].message.content
```

What you see: The function puts the passage in the system message, after the reply policy. Nothing runs yet.

![Create the grounded drafter, step 3](images/create-the-grounded-drafter-3.png)

**Step 4.** At the end of the file, add the `citations` function:

File: `app/grounded.py`

```python
def citations(text):
    return re.findall(r"\[(P\d)\]", text)  # every [P1], [P2], ... in the draft
```

What you see: The pattern finds a square bracket, the letter P, one digit and a closing bracket. The round brackets mark the part to keep, so `findall` returns `P3`, not `[P3]`. Nothing runs yet.

![Create the grounded drafter, step 4](images/create-the-grounded-drafter-4.png)

**Step 5.** Add these lines at the end of the file:

File: `app/grounded.py`

```python
if __name__ == "__main__":
    reply = draft_with_passage(load_ticket("GH-1052"), "hostel late entry")
    print(reply)
    print("Citations:", citations(reply))
```

What you see: The file now drafts GH-1052 with the hostel passage when you run it.

![Create the grounded drafter, step 5](images/create-the-grounded-drafter-5.png)

**Step 6.** In the terminal, run:

```bash
python app/grounded.py
```

What you see: The draft gives the Saturday gate time, 11:00 pm, and cites [P3] after each fact. The last line lists one [P3] for each cited fact. The recorded run had 4.

```text
Dear Student,

Thank you for contacting the Greenhill College help desk. We will reply to your request within 1 working day.

The hostel gate closes at 11:00 pm on Saturdays [P3]. If you return later, you will need a late-entry pass from the Hostel office [P3]. You must apply for this pass at least 1 working day before [P3]. If you have a regular internship, you can ask the warden for a pass covering the whole internship by providing a letter from your employer [P3].

Best regards,  
Greenhill College Help Desk
Citations: ['P3', 'P3', 'P3', 'P3']
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Create the grounded drafter, step 6](images/create-the-grounded-drafter-6.png)

### Redraft policy tickets in the pipeline

**Step 1.** In the editor, open `app/pipeline.py`.

What you see: The editor shows the pipeline from chapter 18.

![Redraft policy tickets in the pipeline, step 1](images/redraft-policy-tickets-in-the-pipeline-1.png)

**Step 2.** Below the line `from classifier import classify`, add this import:

File: `app/pipeline.py`

```python
from grounded import PASSAGES, citations, draft_with_passage
```

What you see: The pipeline can now use the three names from `grounded.py`. Nothing runs yet.

![Redraft policy tickets in the pipeline, step 2](images/redraft-policy-tickets-in-the-pipeline-2.png)

**Step 3.** Below the line `result["id"] = ticket["id"]`, add these three lines:

File: `app/pipeline.py`

```python
    if reply.needs_policy and reply.policy_topic in PASSAGES:  # redraft from the source passage
        result["draft_reply"] = draft_with_passage(ticket, reply.policy_topic)
        result["citations"] = citations(result["draft_reply"])
```

What you see: A policy ticket with a known topic now gets a new draft from its passage. Nothing runs yet.

![Redraft policy tickets in the pipeline, step 3](images/redraft-policy-tickets-in-the-pipeline-3.png)

**Step 4.** Find the two lines you added in chapter 18. The first starts `if status == "Waiting for approval" and reply.needs_policy:` and the second starts `status = "Needs a policy passage"`. Replace both lines with these three:

File: `app/pipeline.py`

```python
    if status == "Waiting for approval" and reply.needs_policy and not result.get("citations"):
        status = "Needs a person"  # missing evidence: no passage supports the reply
        problems.append("missing evidence: the draft cites no source passage")
```

What you see: A policy draft with no citation now gets Needs a person and a missing-evidence problem. Nothing runs yet.

![Redraft policy tickets in the pipeline, step 4](images/redraft-policy-tickets-in-the-pipeline-4.png)

- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The 503 is an HTTP (Hypertext Transfer Protocol) status code, a number the server sends with its answer. The app already tried 3 times, so wait a minute and run the command again.

### Test run

In the terminal, run GH-1052 through the pipeline. On the recorded run, the draft has 4 citations and the status is Waiting for approval.

```bash
python app/pipeline.py GH-1052
```

```text
{
  "category": "Hostel",
  "urgent": false,
  "summary": "The student is asking about the Saturday hostel gate closing time.",
  "draft_reply": "Dear Student,\n\nEvery request gets a reply within 1 working day [P3]. \n\nThe hostel gate closes at 11:00 pm on Saturdays [P3]. If you return later, you need a late-entry pass from the Hostel office, which you must apply for at least 1 working day before [P3]. Since you have a regular internship, you can ask the warden for a pass covering the whole internship by providing a letter from your employer [P3].\n\nBest regards,\nGreenhill College Help Desk",
  "needs_policy": true,
  "policy_topic": "hostel late entry",
  "id": "GH-1052",
  "citations": [
    "P3",
    "P3",
    "P3",
    "P3"
  ],
  "status": "Waiting for approval",
  "problems": []
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch19/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch19/. .
```

The command replaces your files in `app/`, `data/` and `tests/` with the files as they stand after this chapter.
