import re

from loaders import load_ticket

PATTERNS = [  # (a regular expression, the label that replaces what it finds)
    (r"[\w.+-]+@[\w.-]+\w", "[EMAIL]"),  # name@domain.com, without the full stop after it
    (r"(?<!\d)\d{4}[ -]?\d{4}[ -]?\d{4}(?!\d)", "[UTR]"),  # 12 digits, spaces allowed
    (r"(\+91[ -]?)?(?<!\d)[6-9]\d{4}[ -]?\d{5}(?!\d)", "[PHONE]"),  # Indian mobile number
]


def mask(text):
    for pattern, label in PATTERNS:
        text = re.sub(pattern, label, text)  # replace every match with the label
    return text


if __name__ == "__main__":
    print(mask(load_ticket("GH-1050")["message"]))
    print(mask("My UTR is 3021 4587 9912 and I paid on 2 August. Phone +91 91234 56780."))
