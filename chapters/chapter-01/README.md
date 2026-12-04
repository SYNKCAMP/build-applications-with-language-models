# Chapter 1: Explore the starter app and send a first request

These are the steps from the “Build it: send your first request from Python” section of chapter 1 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 10 of the 20 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: send your first request from Python

You open the starter app in a Codespace, a computer in your browser that GitHub runs for you. Then you add a free Gemini key and write a 7-line file that calls the model.

### Open the Codespace and add your key

**Step 1.** In your browser, open https://github.com/SYNKCAMP/build-applications-with-language-models. Sign in to GitHub if the page asks.

What you see: The repository page shows a green Code button. The Codespace runs under your own GitHub account. Synkup doesn’t pay for it. A free account gets 60 hours a month on the default Codespace. This plan needs about 20 to 25 hours.

![Open the Codespace and add your key, step 1](images/open-the-codespace-and-add-your-key-1.jpg)

**Step 2.** Click the green Code button.

What you see: A panel opens with two tabs: Local and Codespaces.

**Step 3.** Click the Codespaces tab.

What you see: The tab shows a Create codespace on main button.

![Open the Codespace and add your key, step 3](images/open-the-codespace-and-add-your-key-3.jpg)

**Step 4.** Click Create codespace on main.

What you see: A new browser tab opens and builds the Codespace. While it builds, it installs the Python packages in `requirements.txt`. After 1 to 2 minutes, the editor opens and shows `README.md`. The bottom left may still say Opening Remote for a minute.

![Open the Codespace and add your key, step 4](images/open-the-codespace-and-add-your-key-4.jpg)

**Step 5.** If a box asks “Do you trust the authors of the files in this folder?”, click Trust Folder & Continue.

What you see: The box closes. The terminal at the bottom of the editor opens. The kit’s files are safe to trust.

![Open the Codespace and add your key, step 5](images/open-the-codespace-and-add-your-key-5.jpg)

**Step 6.** Wait until the terminal stops printing and shows a `$` prompt.

What you see: The prompt ends in `$`. The file list on the left shows the `app`, `checkpoints` and `data` folders.

![Open the Codespace and add your key, step 6](images/open-the-codespace-and-add-your-key-6.jpg)

**Step 7.** In a new browser tab, open aistudio.google.com/apikey and sign in with your Google account.

What you see: Google AI Studio, Google’s site for Gemini keys, opens on its API keys page.

**Step 8.** Click Create API key.

What you see: A box opens where you pick a project.

**Step 9.** Pick a project in the list. If the list is empty, click the button in the box that creates a new project. Then pick that project.

What you see: The page shows your new key.

**Step 10.** Copy the key.

What you see: The key is on your clipboard. On a free key, send only the kit’s made-up tickets. Google’s free tier can use prompts and replies to improve Google products.

**Step 11.** Back in the Codespace, in the terminal, run:

```bash
cp .env.example .env
```

What you see: The terminal prints nothing. A new file, `.env`, appears in the file list on the left. A notice about an environment file may appear at the bottom right. Close it with its X. The app reads `.env` by itself.

![Open the Codespace and add your key, step 11](images/open-the-codespace-and-add-your-key-11.jpg)

**Step 12.** In the editor, open `.env`.

What you see: Line 5 reads `API_KEY=paste-your-key-here`.

![Open the Codespace and add your key, step 12](images/open-the-codespace-and-add-your-key-12.jpg)

**Step 13.** Replace `paste-your-key-here` with your key. Leave no space and no quotes.

What you see: Line 5 now reads `API_KEY=` followed by your key.

**Step 14.** Save the file with Ctrl+S, or Cmd+S on a Mac.

What you see: In a Codespace, the tab never shows a dot, because the Codespace saves as you type. In VS Code on your own computer, the dot on the tab goes away. Nothing runs yet.

### Write your first request

**Step 1.** In the file list on the left, right-click `app`, click New File, type `first_call.py`, then press Enter.

What you see: An empty file named `first_call.py` opens in the editor. The grey hint on line 1 goes away when you paste.

**Step 2.** Paste these lines into `app/first_call.py`:

File: `app/first_call.py`

```python
from client import client, MODEL  # client.py connects to the provider named in .env

response = client.chat.completions.create(  # send one request to the model
    model=MODEL,
    messages=[{"role": "user", "content": "In one sentence, what does a college help desk do?"}],
)
print(response.choices[0].message.content)  # print only the reply text
```

What you see: The editor shows 7 lines. Nothing runs yet.

![Write your first request, step 2](images/write-your-first-request-2.jpg)

**Step 3.** Save the file.

What you see: In a Codespace, the tab never shows a dot, because the Codespace saves as you type. In VS Code on your own computer, the dot on the tab goes away.

- If you see `API_KEY is missing. Copy .env.example to .env, then paste your key after API_KEY=`, check that the file is named `.env`, not `.env.example`, and that you saved it.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The app already tried 3 times. Wait a minute and run the command again.

### Test run

In the terminal, run your first request:

```bash
python app/first_call.py
```

```text
A college help desk serves as the primary single point of contact for students, faculty, and staff seeking technical support, troubleshooting assistance, and IT-related guidance.
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.jpg)

### When you finish for the day

**Step 1.** At the bottom left of the Codespace, click Codespaces.

What you see: A menu opens at the top of the window.

![When you finish for the day, step 1](images/when-you-finish-for-the-day-1.jpg)

**Step 2.** Click Stop Current Codespace.

What you see: The Codespace stops and no longer uses your free hours. Your files stay in it for next time.

### Stuck?

Copy `checkpoints/ch01/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch01/. .
```

The command replaces your files in `app/` with the files as they stand after this chapter.
