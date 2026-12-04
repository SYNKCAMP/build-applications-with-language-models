# Build Applications with Language Models: starter kit

This is the starter kit for Plan 5 of the Synkup Career Pathway. Across the plan's 20 chapters, you build a Python app that drafts replies to help-desk tickets at Greenhill College. Greenhill is a made-up college. Every ticket, name, number and image in this kit is made up.

## What's in the kit

| Folder or file | What it holds |
|---|---|
| `app/client.py` | Connects the app to a language model. You don't change it. |
| `app/loaders.py` | Reads the files in `data/`. You don't change it. |
| `app/` | You add one or two files here in each chapter. |
| `data/tickets.json` | 12 help-desk tickets, GH-1041 to GH-1052. |
| `data/reply_policy.md` | The 7 rules every reply must follow. |
| `data/approval_checklist.md` | The 6 checks a staff member makes before approving a reply. |
| `data/images/` | A made-up UPI payment screenshot and a made-up photo of a hall-ticket error. |
| `data/test_set.jsonl` | 20 test cases. Each case says what a good reply must have, not its exact words. |
| `data/injection_and_pii.json` | Tickets with hidden instructions and personal data, for Module 4. |
| `data/expected_format.json` | The JSON format the app's replies use. |
| `data/policy_passages/` | 4 short Greenhill policy passages, for Module 5. |
| `checkpoints/chNN/` | The app as it stands after chapter NN. |
| `chapters/chapter-NN/` | The Build it steps of chapter NN, with a screenshot of each step. Chapter 20 holds the Run it steps. |
| `walkthroughs/walkthrough-0N/` | The steps of Walkthrough N, with a screenshot of each step. |

## Start in a GitHub Codespace (recommended)

A Codespace is a computer in your browser. Python and the packages are ready, so you install nothing.

1. Sign in to GitHub. If you don't have an account, create a free one at https://github.com/signup.
2. Open this repository on GitHub.
3. Click the green **Code** button.
4. Click the **Codespaces** tab.
5. Click **Create codespace on main**.
6. Wait 1 to 2 minutes. While GitHub builds the Codespace, it installs the packages in `requirements.txt`. Then the editor opens and shows this README.
7. If a box asks "Do you trust the authors of the files in this folder?", click **Trust Folder & Continue**.

GitHub says "You don't have push permissions" for this repository. That's expected. You can change and run every file in your Codespace. You can't change this course repository.

### Free hours

Your Codespace runs under your own GitHub account. Synkup doesn't pay for Codespaces.

1. A free GitHub account gets 120 core hours of Codespace time a month. The default Codespace has 2 cores, so that is 60 hours. It also gets 15 GB of storage.
2. This plan needs about 20 to 25 hours.
3. Stop the Codespace when you finish a session: click **Codespaces** at the bottom left, then **Stop Current Codespace**. A stopped Codespace uses no hours.
4. If you use up the free hours, GitHub stops your Codespace. Your free hours come back at the start of your next billing month. You can also add a payment method on GitHub and pay for extra hours yourself, or run the kit on your own computer (see "Other ways to run the kit").

GitHub's figures were checked in December 2026: https://docs.github.com/en/billing/concepts/product-billing/github-codespaces

## Add your key

1. Get a free Gemini API key at https://aistudio.google.com/apikey. Chapter 1 shows each screen.
2. In the terminal, run `cp .env.example .env`. If a notice about an environment file appears at the bottom right, close it. The app reads `.env` by itself.
3. Open `.env` in the editor.
4. Paste your key after `API_KEY=`. Leave no space and no quotes.
5. Save the file.

Never share `.env` or commit it. The kit's `.gitignore` already keeps it out of Git.

Send only the kit's made-up tickets on a free key. Google's free tier can use your prompts to improve its products.

## Check that it works

Run this in the terminal:

```
python app/first_call.py
```

You get `app/first_call.py` in chapter 1. To try the check before chapter 1, copy the chapter 1 checkpoint first: `cp -r checkpoints/ch01/. .`

You should see one sentence from the model about what a college help desk does.

| If you see | Do this |
|---|---|
| `API_KEY is missing. Copy .env.example to .env, then paste your key after API_KEY=` | Do the steps in "Add your key" again. Check that the file is named `.env`, not `.env.example`. |
| `openai.BadRequestError: Error code: 400` | Your key is wrong, or `.env` still says `paste-your-key-here`. Copy the key from AI Studio again. |
| `openai.NotFoundError: Error code: 404` | The model name in `.env` is wrong. Copy the `MODEL=` line from `.env.example`. |
| `openai.InternalServerError: Error code: 503` | The model is busy. The app already tried 3 times. Wait a minute and run the command again. |

## If you fall behind

Each chapter ends with a checkpoint. To catch up to the end of chapter NN, run this in the terminal from the kit folder:

```
cp -r checkpoints/chNN/. .
```

For example, `cp -r checkpoints/ch05/. .` gives you the app as it stands after chapter 5. The command replaces your files in `app/` with the checkpoint's files. From chapter 12 on, it also replaces your files in `data/` and `tests/`.

## Other ways to run the kit

### On your own computer

1. Install Python 3.10 or newer from https://www.python.org/downloads/.
2. Download this repository: click **Code**, then **Download ZIP**, and unzip it. Or run `git clone` with the repository address.
3. Open a terminal in the kit folder.
4. Run `python -m venv .venv` to create a virtual environment.
5. Run `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\activate` on Windows.
6. Run `pip install -r requirements.txt`.
7. Do the steps in "Add your key".

### With Groq instead of Gemini

1. Get a free key at https://console.groq.com/keys.
2. In `.env`, put a `#` before the 3 Gemini lines.
3. Remove the `#` before the 3 Groq lines, and paste your key.

Skip the image ticket GH-1049 with a Groq key. The kit was tested on Gemini.

### Offline with Ollama

Ollama runs a model on your own computer. It needs about 8 GB of free memory, so it doesn't fit in a free Codespace.

1. Install Ollama from https://ollama.com.
2. Run `ollama pull qwen2.5:7b`.
3. In `.env`, use the 4 Ollama lines from `.env.example`.
