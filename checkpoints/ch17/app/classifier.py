from client import client, MODEL
from loaders import load_tickets

LABELS = ["Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other", "Out of scope"]

EXAMPLES = [  # example pairs: a message and the label we want for it
    ("My exam fee receipt shows the wrong amount.", "Fees"),
    ("The fan in room C-110 has stopped working.", "Hostel"),
    ("When will the revaluation results come out?", "Exams"),
    ("Kal se mera college email login nahi ho raha.", "IT account"),
    ("Can you solve my physics homework for me?", "Out of scope"),  # not a college service
]


def classify(ticket):
    messages = [{"role": "system", "content": "Label each help-desk message with one of: "
                 + ", ".join(LABELS) + ". Use Out of scope for work that isn't a Greenhill College "
                 "service, such as homework or essays. Reply with the label only."}]
    for message, label in EXAMPLES:
        messages.append({"role": "user", "content": message})  # the example message
        messages.append({"role": "assistant", "content": label})  # the answer we want
    messages.append({"role": "user", "content": ticket["message"]})  # the real ticket last
    response = client.chat.completions.create(model=MODEL, messages=messages, temperature=0)
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    for ticket in load_tickets():
        print(ticket["id"], ticket["topic"], "->", classify(ticket))
