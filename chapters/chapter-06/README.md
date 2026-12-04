# Chapter 6: Give examples of the expected output

These are the steps from the “Build it: label tickets with a few-shot prompt” section of chapter 6 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 6 of the 6 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: label tickets with a few-shot prompt

You create `app/classifier.py`. It sends 4 example pairs before each ticket and prints the topic the student picked next to the model’s label.

### Create the labels and the examples

**Step 1.** In the file list on the left, right-click `app`, click New File, type `classifier.py`, then press Enter.

What you see: An empty file named `classifier.py` opens in the editor.

![Create the labels and the examples, step 1](images/create-the-labels-and-the-examples-1.png)

**Step 2.** Paste these lines into the empty file:

File: `app/classifier.py`

```python
from client import client, MODEL
from loaders import load_tickets

LABELS = ["Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other"]
```

What you see: The editor shows the 6 labels. Nothing runs yet.

![Create the labels and the examples, step 2](images/create-the-labels-and-the-examples-2.png)

**Step 3.** Below the `LABELS` line, leave one empty line. Then add the example pairs:

File: `app/classifier.py`

```python
EXAMPLES = [  # example pairs: a message and the label we want for it
    ("My exam fee receipt shows the wrong amount.", "Fees"),
    ("The fan in room C-110 has stopped working.", "Hostel"),
    ("When will the revaluation results come out?", "Exams"),
    ("Kal se mera college email login nahi ho raha.", "IT account"),
]
```

What you see: The editor shows 4 pairs. Each pair is a message and a label inside round brackets. Python calls a pair like this a tuple. One message is in Hinglish, like GH-1044.

![Create the labels and the examples, step 3](images/create-the-labels-and-the-examples-3.png)

### Add the classify function

**Step 1.** Below the `]` that closes `EXAMPLES`, leave two empty lines. Then add the `classify` function:

File: `app/classifier.py`

```python
def classify(ticket):
    messages = [{"role": "system", "content": "Label each help-desk message with one of: "
                 + ", ".join(LABELS) + ". Reply with the label only."}]
    for message, label in EXAMPLES:
        messages.append({"role": "user", "content": message})  # the example message
        messages.append({"role": "assistant", "content": label})  # the answer we want
    messages.append({"role": "user", "content": ticket["message"]})  # the real ticket last
    response = client.chat.completions.create(model=MODEL, messages=messages, temperature=0)
    return response.choices[0].message.content.strip()
```

What you see: The editor shows the function. `", ".join(LABELS)` writes the labels as one line with commas. `.strip()` removes spaces and line breaks around the label.

![Add the classify function, step 1](images/add-the-classify-function-1.png)

**Step 2.** Below the `classify` function, leave two empty lines. Then add the block that labels every ticket:

File: `app/classifier.py`

```python
if __name__ == "__main__":
    for ticket in load_tickets():
        print(ticket["id"], ticket["topic"], "->", classify(ticket))
```

What you see: The editor shows the loop over all 12 tickets. Nothing runs yet.

![Add the classify function, step 2](images/add-the-classify-function-2.png)

- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The 503 is an HTTP (HyperText Transfer Protocol) status code: a number the server sends back about your request. The app already tried 3 times. Wait a minute and run the command again.

### Test run

In the terminal, label all 12 tickets. It took about 2 minutes on the recorded run.

```bash
python app/classifier.py
```

```text
GH-1041 Fees -> Fees
GH-1042 Exams -> Exams
GH-1043 IT account -> IT account
GH-1044 Other -> Scholarship
GH-1045 Hostel -> Hostel
GH-1046 Fees -> Fees
GH-1047 Other -> Fees
GH-1048 Exams -> Exams
GH-1049 Fees -> Fees
GH-1050 IT account -> IT account
GH-1051 Other -> Other
GH-1052 Hostel -> Hostel
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch06/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch06/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
