import re

from client import client, MODEL
from drafter import INSTRUCTIONS
from loaders import load_text, load_ticket
from prompts import DRAFT_TEMPLATE, fill

PASSAGES = {  # policy topic -> the file that holds its source passage
    "scholarship dates": "policy_passages/scholarship_dates.md",
    "answer-sheet viewing": "policy_passages/answer_sheet_viewing.md",
    "hostel late entry": "policy_passages/hostel_late_entry.md",
    "fee refund": "policy_passages/fee_refund.md",
}

GROUNDING = """Use only the source passage below for Greenhill rules, dates and times.
After each fact from the passage, cite its ID in square brackets, like [P3].
If the passage doesn't answer the question, say that the office will confirm. Don't guess."""


def draft_with_passage(ticket, topic):
    passage = load_text(PASSAGES[topic])
    messages = [
        {"role": "system", "content": INSTRUCTIONS + "\n\n" + GROUNDING + "\n\nSource passage:\n" + passage},
        {"role": "user", "content": fill(DRAFT_TEMPLATE, ticket)},
    ]
    response = client.chat.completions.create(model=MODEL, messages=messages, temperature=0)
    return response.choices[0].message.content


def citations(text):
    return re.findall(r"\[(P\d)\]", text)  # every [P1], [P2], ... in the draft


if __name__ == "__main__":
    reply = draft_with_passage(load_ticket("GH-1052"), "hostel late entry")
    print(reply)
    print("Citations:", citations(reply))
