import base64
import json

from client import client, MODEL
from loaders import DATA, load_ticket

ASK = ('Find the payment details in this help-desk ticket. Return JSON with the keys '
       '"amount", "utr" and "payment_date". Use null for a value you can\'t find.')


def image_part(path):
    data = base64.b64encode((DATA / path).read_bytes()).decode()  # image bytes as Base64 text
    return {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{data}"}}


def extract_details(ticket):
    content = [{"type": "text", "text": ASK + "\nMessage: " + ticket["message"]}]
    if "image" in ticket:  # only some tickets have an image
        content.append(image_part(ticket["image"]))
    response = client.chat.completions.create(
        model=MODEL, messages=[{"role": "user", "content": content}],
        response_format={"type": "json_object"},
    )
    return json.loads(response.choices[0].message.content)


if __name__ == "__main__":
    for ticket_id in ["GH-1041", "GH-1049"]:
        print(ticket_id, extract_details(load_ticket(ticket_id)))
