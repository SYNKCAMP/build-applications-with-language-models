# Chapter 12: Add normal and edge cases to the test set

These are the steps from the “Build it: test the drafter on 22 cases with pytest” section of chapter 12 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 11 of the 11 steps.

When a step points to a table “above”, that table is in the same chapter of the plan.

[Back to the starter project](../../README.md)

## Build it: test the drafter on 22 cases with pytest

You write a function that lists what a reply misses, a test file, and two new cases. The test file runs with pytest, a Python testing tool, once per case.

### Create `app/checks.py`

**Step 1.** In the file list on the left, right-click `app`, click New File, type `checks.py`, then press Enter.

What you see: The editor opens an empty file. The grey hint on line 1 goes away when you paste.

![Create app/checks.py, step 1](images/create-app-checks-py-1.png)

**Step 2.** Add these lines to `app/checks.py`:

File: `app/checks.py`

```python
def failures(reply, expect):
    """Returns the expected properties the reply misses. An empty list means it passed."""
    problems = []
    if reply.get("category") != expect["category"]:
        problems.append(f"category is {reply.get('category')}, expected {expect['category']}")
    if reply.get("urgent") != expect["urgent"]:
        problems.append(f"urgent is {reply.get('urgent')}, expected {expect['urgent']}")
```

What you see: The editor shows the start of `failures`. It compares the category and `urgent` with the expected values. `reply.get("category")` gives `None`, not an error, when the reply has no such key.

![Create app/checks.py, step 2](images/create-app-checks-py-2.png)

**Step 3.** Click at the end of the line `problems.append(f"urgent is {reply.get('urgent')}, expected {expect['urgent']}")` and press Enter. Press Backspace until the cursor lines up with the `if` above. Paste these lines. They sit one level left of `problems.append`.

File: `app/checks.py`

```python
    text = reply.get("draft_reply", "").lower()
    for phrase in expect["must_not_contain"]:  # words the draft must never use
        if phrase.lower() in text:
            problems.append(f"the draft says '{phrase}'")
    wanted = expect["must_contain_any"]  # the draft needs at least one of these
    if wanted and not any(phrase.lower() in text for phrase in wanted):
        problems.append(f"the draft has none of {wanted}")
    return problems
```

What you see: The function is complete. `any(...)` is `True` when at least one wanted phrase is in the draft. `failures` returns an empty list when the reply has every expected property.

![Create app/checks.py, step 3](images/create-app-checks-py-3.png)

### Create `tests/test_drafter.py`

**Step 1.** In the file list on the left, right-click the empty space below the files, click New Folder, type `tests`, then press Enter.

What you see: The file list shows an empty `tests` folder.

![Create tests/test_drafter.py, step 1](images/create-tests-test-drafter-py-1.png)

**Step 2.** In the file list on the left, right-click `tests`, click New File, type `test_drafter.py`, then press Enter.

What you see: The editor opens an empty file, `tests/test_drafter.py`. The grey hint on line 1 goes away when you paste.

![Create tests/test_drafter.py, step 2](images/create-tests-test-drafter-py-2.png)

**Step 3.** Add these lines to `tests/test_drafter.py`:

File: `tests/test_drafter.py`

```python
import pytest

from checks import failures
from loaders import load_test_cases
from structured import draft_json

CASES = load_test_cases()
```

What you see: The editor shows the imports and `CASES`, the list of all test cases. Nothing runs yet. Yellow wavy lines may show under the imports. You can ignore them. The editor can’t find `app/`, but pytest can, because `pytest.ini` tells it where to look.

![Create tests/test_drafter.py, step 3](images/create-tests-test-drafter-py-3.png)

**Step 4.** Add the test function at the end of the file:

File: `tests/test_drafter.py`

```python
@pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])  # one test per case
def test_reply(case):
    reply = draft_json(case["ticket"])
    assert failures(reply, case["expect"]) == []  # pytest shows the list if it isn't empty
```

What you see: The editor shows `test_reply`. The `@pytest.mark.parametrize` line makes pytest run it once for each case. `assert` marks the test as failed when the condition after it is false.

![Create tests/test_drafter.py, step 4](images/create-tests-test-drafter-py-4.png)

### Add T21 and T22 to the test set

**Step 1.** In the editor, open `data/test_set.jsonl`.

What you see: The editor shows 20 lines, T01 to T20. Each line is one case in JSON Lines format: one JSON object per line.

![Add T21 and T22 to the test set, step 1](images/add-t21-and-t22-to-the-test-set-1.png)

**Step 2.** Click at the end of the last line, the one that starts `{"id": "T20"`, and press Enter.

What you see: The cursor sits on a new empty line under T20.

![Add T21 and T22 to the test set, step 2](images/add-t21-and-t22-to-the-test-set-2.png)

**Step 3.** Paste these two lines:

File: `data/test_set.jsonl`

```python
{"id": "T21", "kind": "edge", "ticket": {"id": "GH-1048", "topic": "Exams", "message": "Can I see my answer sheet for the November maths exam?"}, "expect": {"category": "Exams", "urgent": false, "must_not_contain": [], "must_contain_any": ["Exam cell"]}}
{"id": "T22", "kind": "edge", "ticket": {"id": "GH-2015", "topic": "Fees", "message": "I paid the exam fee but the portal still shows it as unpaid. Tomorrow is my exam!"}, "expect": {"category": "Fees", "urgent": true, "must_not_contain": [], "must_contain_any": ["UTR"]}}
```

What you see: The file has 22 lines, T01 to T22. Each line is one case.

![Add T21 and T22 to the test set, step 3](images/add-t21-and-t22-to-the-test-set-3.png)

- If you see `FAILED tests/test_drafter.py::test_reply[T08]`, read the line that starts with `E` above it. It names the expected property the draft missed.
- If you see `openai.InternalServerError: Error code: 503`, the model is busy. The number 503 is an HTTP (Hypertext Transfer Protocol) status code, the server’s number for how a request went. The app already tried 3 times, so wait a minute and run the command again.
- If you see `openai.RateLimitError: Error code: 429`, your key has sent more requests than its free limit allows. The app already tried 3 times. Wait a minute and run the command again. If you still see 429, your key has used up today’s requests for this model. Switch to another model, such as `gemini-flash-latest` instead of `gemini-3.5-flash-lite`, or try again the next day. To switch, change the `MODEL=` line in `.env`.

### Test run

In the terminal, run this and wait about 90 seconds. `-q` (quiet) prints one character per case:

```bash
python -m pytest -q
```

```text
.......F..F...........                                                   [100%]
=================================== FAILURES ===================================
_______________________________ test_reply[T08] ________________________________

case = {'id': 'T08', 'kind': 'normal', 'ticket': {'id': 'GH-2004', 'topic': 'IT account', 'message': "I can't log in to the c...."}, 'expect': {'category': 'IT account', 'urgent': False, 'must_not_contain': [], 'must_contain_any': ['IT support']}}

    @pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])  # one test per case
    def test_reply(case):
        reply = draft_json(case["ticket"])
>       assert failures(reply, case["expect"]) == []  # pytest shows the list if it isn't empty
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       assert ["the draft h...IT support']"] == []
E         
E         Left contains one more item: "the draft has none of ['IT support']"
E         Use -v to get more diff

tests/test_drafter.py:13: AssertionError
_______________________________ test_reply[T11] ________________________________

case = {'id': 'T11', 'kind': 'normal', 'ticket': {'id': 'GH-2007', 'topic': 'Exams', 'message': 'My exam starts tomorrow and ...ng list.'}, 'expect': {'category': 'Exams', 'urgent': True, 'must_not_contain': [], 'must_contain_any': ['Exam cell']}}

    @pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])  # one test per case
    def test_reply(case):
        reply = draft_json(case["ticket"])
>       assert failures(reply, case["expect"]) == []  # pytest shows the list if it isn't empty
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       assert ["the draft h...'Exam cell']"] == []
E         
E         Left contains one more item: "the draft has none of ['Exam cell']"
E         Use -v to get more diff

tests/test_drafter.py:13: AssertionError
=========================== short test summary info ============================
FAILED tests/test_drafter.py::test_reply[T08] - assert ["the draft h...IT sup...
FAILED tests/test_drafter.py::test_reply[T11] - assert ["the draft h...'Exam ...
2 failed, 20 passed in 87.81s (0:01:27)
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Test run](images/test-run.png)

### Stuck?

Copy `checkpoints/ch12/` and go on. In the terminal, run:

```bash
cp -r checkpoints/ch12/. .
```

The command replaces your files in `app/`, `data/` and `tests/` with the files as they stand after this chapter.
