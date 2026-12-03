import json
import sys

from pydantic import ValidationError

from classifier import classify
from grounded import PASSAGES, citations, draft_with_passage
from loaders import load_ticket, load_tickets
from log import log_call
from mask import mask
from review import review
from schema import TicketReply
from structured import draft_json

DECLINE = ("Thank you for writing to the Greenhill help desk. We answer questions about fees, "
           "the hostel, exams, IT accounts and scholarships, so we can't help with this request.")


def run(ticket):
    ticket = dict(ticket)  # a copy, so the original ticket stays as it was
    ticket["message"] = mask(ticket["message"])  # rule 7: no phone, email or UTR leaves the app
    label = classify(ticket)  # step 1: pick the category
    if label == "Out of scope":  # decline work outside the help desk's job
        return {"id": ticket["id"], "category": label, "status": "Declined", "draft_reply": DECLINE}
    ticket["topic"] = label  # chaining: step 1's answer goes into step 2's prompt
    data = draft_json(ticket)  # step 2: draft the reply as JSON
    try:
        reply = TicketReply.model_validate(data)  # step 3: check the JSON
    except ValidationError as error:
        return {"id": ticket["id"], "status": "Needs a person", "problem": str(error)}
    result = reply.model_dump()  # the checked reply as a dictionary
    result["id"] = ticket["id"]
    if reply.needs_policy and reply.policy_topic in PASSAGES:  # redraft from the source passage
        result["draft_reply"] = draft_with_passage(ticket, reply.policy_topic)
        result["citations"] = citations(result["draft_reply"])
    status, problems = review(result)  # step 4: check the draft against the checklist
    if status == "Waiting for approval" and reply.needs_policy and not result.get("citations"):
        status = "Needs a person"  # missing evidence: no passage supports the reply
        problems.append("missing evidence: the draft cites no source passage")
    result["status"] = status
    result["problems"] = problems
    return result


def run_and_log(ticket):
    result = run(ticket)
    log_call(ticket["id"], mask(ticket["message"]), result)  # log the masked message, never the raw one
    return result


if __name__ == "__main__":
    ids = sys.argv[1:] or ["GH-1041"]  # ticket IDs typed after the command
    tickets = load_tickets() if ids == ["all"] else [load_ticket(i) for i in ids]
    for ticket in tickets:
        print(json.dumps(run_and_log(ticket), indent=2, ensure_ascii=False))
