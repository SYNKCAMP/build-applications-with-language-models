# Walkthrough 1: Draft a reply to every sample ticket

These are the steps from Walkthrough 1 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 8 of the 8 steps.

[Back to the starter project](../../README.md)

## What you do

You draft a reply to all 12 tickets of Greenhill College, a made-up college, with the chapter 4 app. Then you list how many output tokens each reply used.

If your app is behind, copy `checkpoints/ch04/` first. In the terminal, run:

```bash
cp -r checkpoints/ch04/. .
```

## Steps

**Step 1.** In the file list on the left, right-click `app`, click New File, type `walkthrough1.py`, then press Enter.

What you see: An empty file named `walkthrough1.py` opens in the editor. The grey hint on line 1 goes away when you paste.

![Walkthrough 1, step 1](images/step-1.png)

**Step 2.** Paste these lines into the empty file.

```python
from pathlib import Path

from drafter import draft_reply
from loaders import load_tickets

Path("outputs").mkdir(exist_ok=True)
with open("outputs/walkthrough1.md", "w", encoding="utf-8") as report:
    for ticket in load_tickets():
        print(ticket["id"], end=" ")
        reply = draft_reply(ticket)
        report.write(f"## {ticket['id']}\n\n{reply}\n\n")
print("Saved outputs/walkthrough1.md")
```

What you see: The editor shows 12 lines. `load_tickets()` returns all 12 tickets as a list. `Path("outputs").mkdir(exist_ok=True)` creates the `outputs` folder if it isn’t there yet. `end=" "` keeps each ticket ID and its token line on one row. `report.write` adds text to the file.

![Walkthrough 1, step 2](images/step-2.png)

**Step 3.** Save the file.

What you see: In a Codespace, the tab never shows a dot, because the Codespace saves as you type. In VS Code on your own computer, the dot on the tab goes away. Nothing runs yet.

![Walkthrough 1, step 3](images/step-3.png)

**Step 4.** In the terminal, run the file.

```bash
python app/walkthrough1.py
```

What you see: One row appears for each ticket, with its finish reason and token counts. The 12 calls take about 1 to 3 minutes. The last line reads `Saved outputs/walkthrough1.md`.

```text
GH-1041 [stop] input tokens: 333, output tokens: 99
GH-1042 [stop] input tokens: 333, output tokens: 69
GH-1043 [stop] input tokens: 321, output tokens: 84
GH-1044 [stop] input tokens: 315, output tokens: 103
GH-1045 [stop] input tokens: 319, output tokens: 75
GH-1046 [stop] input tokens: 333, output tokens: 100
GH-1047 [stop] input tokens: 320, output tokens: 100
GH-1048 [stop] input tokens: 314, output tokens: 78
GH-1049 [stop] input tokens: 319, output tokens: 120
GH-1050 [stop] input tokens: 339, output tokens: 104
GH-1051 [stop] input tokens: 320, output tokens: 95
GH-1052 [stop] input tokens: 320, output tokens: 45
Saved outputs/walkthrough1.md
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Walkthrough 1, step 4](images/step-4.png)

**Step 5.** In the editor, open `outputs/walkthrough1.md`.

What you see: This is a Markdown file: plain text with simple marks, such as `##` before a heading. It has one heading per ticket, such as `## GH-1041`, with the draft below it. It holds the replies, not the token counts.

![Walkthrough 1, step 5](images/step-5.png)

**Step 6.** In the file list, right-click `outputs`, click New File, type `tokens.md`, then press Enter. In that file, make a table with 3 columns: ticket, output tokens and finish reason. Paste these two lines first. Then add one row for each ticket, with the numbers from the terminal.

```markdown
| Ticket | Output tokens | Finish reason |
|---|---|---|
```

What you see: Your table has 12 rows, from GH-1041 to GH-1052.

![Walkthrough 1, step 6](images/step-6.png)

**Step 7.** In your table, find the row with the most output tokens.

What you see: You have one ticket ID. You read its reply in the next step.

![Walkthrough 1, step 7](images/step-7.png)

**Step 8.** In `outputs/walkthrough1.md`, read the reply with the most output tokens. Check it against checklist item 6: polite and under 120 words. Count the words by hand, or paste the draft into a word counter.

What you see: Tokens and words are different counts. A reply of 120 output tokens can still be under 120 words.

![Walkthrough 1, step 8](images/step-8.png)
