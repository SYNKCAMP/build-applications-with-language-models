from typing import Literal

from pydantic import BaseModel, Field


class TicketReply(BaseModel):  # the fields every reply must have
    category: Literal["Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other"]  # allowed values
    urgent: bool
    summary: str = Field(min_length=1)  # at least 1 character
    draft_reply: str = Field(min_length=1)
