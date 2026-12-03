"""Reads the kit's data files. You don't need to change this file."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load_tickets():
    """Returns every ticket in data/tickets.json as a list of dictionaries."""
    return json.loads((DATA / "tickets.json").read_text(encoding="utf-8"))


def load_ticket(ticket_id):
    """Returns one ticket, for example load_ticket("GH-1041")."""
    for ticket in load_tickets():
        if ticket["id"] == ticket_id:
            return ticket
    raise KeyError(f"No ticket with id {ticket_id} in data/tickets.json")


def load_text(name):
    """Returns the text of a file in data/, for example load_text("reply_policy.md")."""
    return (DATA / name).read_text(encoding="utf-8")


def load_test_cases():
    """Returns every case in data/test_set.jsonl. Each line is one case."""
    lines = (DATA / "test_set.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]
