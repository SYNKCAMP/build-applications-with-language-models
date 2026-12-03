DRAFT_TEMPLATE = """Ticket: {ticket_id}
Topic: {topic}
Message: {message}

Write a reply to this student in under 120 words."""  # {name} marks a placeholder


def fill(template, ticket):
    return template.format(  # put the ticket's values into the placeholders
        ticket_id=ticket["id"], topic=ticket["topic"], message=ticket["message"]
    )
