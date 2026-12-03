import time
from pathlib import Path

from client import PAUSE_SECONDS
from drafter import draft_reply
from loaders import load_ticket

MODELS = ["gemini-3.5-flash-lite", "gemini-3-flash-preview", "gemma-4-31b-it"]  # Groq: see the chapter
TICKETS = ["GH-1041", "GH-1043", "GH-1045"]

Path("outputs").mkdir(exist_ok=True)  # a folder for the saved replies
with open("outputs/compare_models.md", "w", encoding="utf-8") as report:
    for model in MODELS:
        for ticket_id in TICKETS:
            time.sleep(PAUSE_SECONDS)  # wait first, so the pause in client.py isn't timed
            start = time.perf_counter()  # the clock before the request
            try:
                reply = draft_reply(load_ticket(ticket_id), model=model)
            except Exception as error:  # a model can be busy (503) or missing (404)
                print(f"{model:24} {ticket_id}  error: {error}")
                continue  # go on with the next ticket
            seconds = time.perf_counter() - start  # how long the reply took
            print(f"{model:24} {ticket_id}  {seconds:5.1f} s  {len(reply.split()):3} words")
            report.write(f"## {model} · {ticket_id} · {seconds:.1f} s\n\n{reply}\n\n")
print("Replies saved in outputs/compare_models.md")
