import sys

from checks import failures
from client import MODEL
from drafter import INSTRUCTIONS
from loaders import load_test_cases
from structured import draft_json

PROMPTS = {
    "v1": INSTRUCTIONS,  # the baseline: the prompt you have now
    "v2": INSTRUCTIONS + "\nBefore you write, check rule 5 to decide if the ticket is urgent."
                         "\nIn the reply, name the office from the office list.",
}


def pass_rate(prompt_name, model, temperature=0):
    cases = load_test_cases()
    passed = 0
    for case in cases:
        reply = draft_json(case["ticket"], instructions=PROMPTS[prompt_name],
                           model=model, temperature=temperature)
        if failures(reply, case["expect"]) == []:
            passed += 1
    return passed, len(cases)


if __name__ == "__main__":
    model = sys.argv[1] if len(sys.argv) > 1 else MODEL  # a model name typed after the command
    for prompt_name in PROMPTS:
        passed, total = pass_rate(prompt_name, model)
        print(f"prompt {prompt_name}  {model:24} {passed:2}/{total} passed ({passed / total:.0%})")
