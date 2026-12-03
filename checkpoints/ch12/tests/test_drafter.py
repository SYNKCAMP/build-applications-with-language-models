import pytest

from checks import failures
from loaders import load_test_cases
from structured import draft_json

CASES = load_test_cases()


@pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])  # one test per case
def test_reply(case):
    reply = draft_json(case["ticket"])
    assert failures(reply, case["expect"]) == []  # pytest shows the list if it isn't empty
