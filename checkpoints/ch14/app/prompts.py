DRAFT_TEMPLATE = """Ticket: {ticket_id}
Topic: {topic}
The student's message is between the <ticket> tags:
<ticket>
{message}
</ticket>

Write a reply to this student in under 120 words."""  # {name} marks a placeholder


def fill(template, ticket):
    message = ticket["message"].replace("<ticket>", "").replace("</ticket>", "")  # no fake tags
    return template.format(  # put the ticket's values into the placeholders
        ticket_id=ticket["id"], topic=ticket["topic"], message=message
    )
