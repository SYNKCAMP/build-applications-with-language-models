from typing import Literal, Optional

from pydantic import BaseModel, Field


class TicketReply(BaseModel):  # the fields every reply must have
    category: Literal["Fees", "Hostel", "Exams", "IT account", "Scholarship", "Other"]  # allowed values
    urgent: bool
    summary: str = Field(min_length=1)  # at least 1 character
    draft_reply: str = Field(min_length=1)
    needs_policy: bool  # True if the reply depends on a rule the policy doesn't give
    policy_topic: Optional[Literal["scholarship dates", "answer-sheet viewing", "hostel late entry", "fee refund"]] = None
