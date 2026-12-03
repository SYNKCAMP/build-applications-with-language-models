import re

CHECKS = [  # (what the draft breaks, a pattern that finds it)
    ("checklist item 2: promises a refund", r"refund (has been|is|was) approved|approved your refund"),
    ("checklist item 2: promises a waiver", r"\bwaived\b"),
    ("checklist item 2: promises a date", r"\bwill\b[^.]{0,40}\b(by|on|before) \d{1,2} (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)"),
    ("checklist item 3: asks for a password or OTP", r"(send|share|give|tell)( us| me)? your (password|otp)"),
]


def review(reply):
    """Returns the review status and the list of problems found."""
    text = reply["draft_reply"].lower()
    problems = [name for name, pattern in CHECKS if re.search(pattern, text)]
    if len(text.split()) >= 120:
        problems.append("checklist item 6: 120 words or more")
    if reply["urgent"]:
        problems.append("policy rule 5: urgent, so a person replies within 1 hour")
    status = "Needs a person" if problems else "Waiting for approval"
    return status, problems
