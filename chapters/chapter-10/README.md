# Chapter 10: Extract ticket details from text and images

These are the steps from the “Build it: read payment details from a ticket and its screenshot” section of chapter 10 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 6 of the 6 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: read payment details from a ticket and its screenshot

You create `app/extract.py`, which gets a ticket’s payment details back as JSON. If your `.env` uses Groq, the other free provider in the kit, skip the image ticket GH-1049.

### Create `app/extract.py`

**Step 1.** In the file list on the left, right-click `app`, click New File, type `extract.py`, then press Enter.

What you see: The editor opens an empty file. The grey hint on line 1 goes away when you paste.

![Create app/extract.py, step 1](images/create-app-extract-py-1.png)

**Step 2.** Add these lines at the top of `app/extract.py`:

File: `app/extract.py`

```python
import base64
import json

from client import client, MODEL
from loaders import DATA, load_ticket

ASK = ('Find the payment details in this help-desk ticket. Return JSON with the keys '
       '"amount", "utr" and "payment_date". Use null for a value you can\'t find.')
```

What you see: The editor shows the imports and the `ASK` question. Nothing runs yet.

![Create app/extract.py, step 2](images/create-app-extract-py-2.png)

**Step 3.** Below `ASK`, leave two empty lines. Then add the `image_part` function:

File: `app/extract.py`

```python
def image_part(path):
    data = base64.b64encode((DATA / path).read_bytes()).decode()  # image bytes as Base64 text
    return {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{data}"}}
```

What you see: The editor shows `image_part`. `DATA / path` joins the data folder and the file name, and `read_bytes()` reads the file as raw bytes. `.decode()` turns the Base64 bytes into an ordinary string.

![Create app/extract.py, step 3](images/create-app-extract-py-3.png)

**Step 4.** Below `image_part`, leave two empty lines. Then add the `extract_details` function:

File: `app/extract.py`

```python
def extract_details(ticket):
    content = [{"type": "text", "text": ASK + "\nMessage: " + ticket["message"]}]
    if "image" in ticket:  # only some tickets have an image
        content.append(image_part(ticket["image"]))
    response = client.chat.completions.create(
        model=MODEL, messages=[{"role": "user", "content": content}],
        response_format={"type": "json_object"},
    )
    return json.loads(response.choices[0].message.content)
```

What you see: The editor shows `extract_details`. `if "image" in ticket` is true only when the ticket dictionary has an `"image"` key, so only then does the image part go in.

![Create app/extract.py, step 4](images/create-app-extract-py-4.png)

**Step 5.** Leave two empty lines. Then add these lines at the end of the file:

File: `app/extract.py`

```python
if __name__ == "__main__":
    for ticket_id in ["GH-1041", "GH-1049"]:
        print(ticket_id, extract_details(load_ticket(ticket_id)))
```

What you see: The file is complete. It runs two tickets when you run it. If your `.env` uses Groq, delete `"GH-1049"` from the list in this step's lines.

![Create app/extract.py, step 5](images/create-app-extract-py-5.png)

- If you see `openai.BadRequestError: Error code: 400`, the server rejected the request. The number 400 is an HTTP (Hypertext Transfer Protocol) status code that means “bad request”. Check that the image URL starts with `data:image/png;base64,`.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The app already tried 3 times, so wait a minute and run the command again.

### Test run

In the terminal, run:

```bash
python app/extract.py
```

```text
GH-1041 {'amount': '₹42,500', 'utr': None, 'payment_date': '2 August'}
GH-1049 {'amount': '1,800', 'utr': '4187 2290 6631', 'payment_date': '28 Nov 2026, 11:42 am'}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch10/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch10/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
