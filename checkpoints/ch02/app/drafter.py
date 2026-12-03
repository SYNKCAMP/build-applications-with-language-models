from client import client, MODEL
from loaders import load_text, load_ticket

POLICY = load_text("reply_policy.md")  # the 7 rules every reply must follow

INSTRUCTIONS = (
    "You draft replies for the Greenhill College help desk.\n"
    "A staff member reads each draft before it is sent.\n"
    "Follow this reply policy:\n" + POLICY
)


def draft_reply(ticket):
    messages = [
        {"role": "system", "content": INSTRUCTIONS},  # how the model should behave
        {"role": "user", "content": f"Topic: {ticket['topic']}\nMessage: {ticket['message']}"},
    ]
    response = client.chat.completions.create(model=MODEL, messages=messages)
    return response.choices[0].message.content


if __name__ == "__main__":  # runs only when you run this file
    print(draft_reply(load_ticket("GH-1041")))
