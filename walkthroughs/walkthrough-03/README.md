# Walkthrough 3: Measure the drafter on the test set

These are the steps from Walkthrough 3 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 7 of the 7 steps.

[Back to the starter project](../../README.md)

## What you do

You run the test set with pytest, the Python testing tool from chapter 12. Then you score both prompts on two models. You finish with a pass-rate table for Ananya, the made-up coordinator at Greenhill College, a made-up college.

If your app is behind, copy `checkpoints/ch13/` first. In the terminal, run:

```bash
cp -r checkpoints/ch13/. .
```

## Steps

**Step 1.** If you fell behind, copy the chapter 13 checkpoint first. In the terminal, run:

```bash
cp -r checkpoints/ch13/. .
```

What you see: The terminal prints nothing. Your `app/`, `tests/` and `data/test_set.jsonl` now match chapter 13.

![Walkthrough 3, step 1](images/step-1.png)

**Step 2.** In the terminal, run the test set with pytest:

```bash
python -m pytest -q
```

What you see: After about 2 minutes, a row of dots prints, one dot for each case that passed. Your count can differ, because the model’s wording changes from run to run.

```text
......................                                                   [100%]
22 passed in 113.08s (0:01:53)
```

_Recorded on gemini-3.5-flash-lite on 4 December 2026. Your wording will differ._

![Walkthrough 3, step 2](images/step-2.png)

**Step 3.** If a case failed, scroll up to it in the terminal. Read the line that starts with `E`. It names the expected property the draft missed.

What you see: On the recorded run, all 22 cases passed, so no `E` lines printed. In chapter 12, before temperature 0, the `E` lines for T08 and T11 said the draft didn’t name the office.

![Walkthrough 3, step 3](images/step-3.png)

**Step 4.** In the editor, create `outputs/walkthrough3.md`. Write one line for each failed case. Say whether the draft or the test is wrong, and why. If every case passed, write that down instead.

What you see: You have one line per failed case, as a reviewer would write it, or one line that says every case passed.

![Walkthrough 3, step 4](images/step-4.png)

**Step 5.** In the terminal, score both prompts on the default model:

```bash
python app/evaluate.py
```

What you see: After about 5 minutes, two lines print, one for each prompt.

```text
prompt v1  gemini-3.5-flash-lite    22/22 passed (100%)
prompt v2  gemini-3.5-flash-lite    22/22 passed (100%)
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Walkthrough 3, step 5](images/step-5.png)

**Step 6.** In the terminal, score both prompts on a second model:

```bash
python app/evaluate.py gemini-flash-lite-latest
```

What you see: After about 7 minutes, two more lines print for `gemini-flash-lite-latest`. If you see `openai.RateLimitError: Error code: 429`, your key has used up its free requests for this model. Wait a minute and run the command again. If you still see 429, try again the next day, and fill in the two step 5 rows for now.

```text
prompt v1  gemini-flash-lite-latest 20/22 passed (91%)
prompt v2  gemini-flash-lite-latest 22/22 passed (100%)
```

_Recorded on gemini-flash-lite-latest on 3 December 2026. Your wording will differ._

![Walkthrough 3, step 6](images/step-6.png)

**Step 7.** In `outputs/walkthrough3.md`, below your notes, make a table with the columns prompt, model, passed and pass rate. Add one row for each line from steps 5 and 6.

What you see: Your table has 4 rows, two for each model. If step 6 stopped with a 429 error, it has 2 rows for now.

![Walkthrough 3, step 7](images/step-7.png)
