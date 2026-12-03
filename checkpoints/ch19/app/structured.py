import json

from client import client, MODEL
from drafter import INSTRUCTIONS
from loaders import load_ticket
from prompts import DRAFT_TEMPLATE, fill
from schema import TicketReply

FORMAT = """Return only a JSON object with these keys:
"category": one of "Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other"
"urgent": true or false
"summary": one sentence under 25 words
"draft_reply": the reply to the student, under 120 words
"needs_policy": true if a correct reply needs a Greenhill rule that the reply policy doesn't give, such as a date, a time, a fee or an exam rule
"policy_topic": one of "scholarship dates", "answer-sheet viewing", "hostel late entry", "fee refund", or null"""


def draft_json(ticket, instructions=INSTRUCTIONS, model=MODEL, temperature=0):
    messages = [
        {"role": "system", "content": instructions + "\n\n" + FORMAT},
        {"role": "user", "content": fill(DRAFT_TEMPLATE, ticket)},
    ]
    response = client.chat.completions.create(
        model=model, messages=messages,
        temperature=temperature,  # 0 gives the most repeatable replies
        response_format={"type": "json_object"},  # JSON mode: the reply must be valid JSON
    )
    return json.loads(response.choices[0].message.content)  # parse the text into a dictionary


def draft_checked(ticket):
    data = draft_json(ticket)
    return TicketReply.model_validate(data)  # raises ValidationError if a field is wrong


if __name__ == "__main__":
    reply = draft_checked(load_ticket("GH-1041"))
    print(reply)
