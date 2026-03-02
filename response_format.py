"""
File: response_format.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This file defines the structured response formats for the different agents in the application.
These formats ensure that the agents provide consistent and organized responses that can be easily interpreted and used by other components of the system.

Classes:
- `NextAction`: An enumeration of possible next actions for the refund agent.
- `SourceItem`: A model representing a single source reference used in the answer.
- `Inquiry`: A model for the structured response format of general inquiries, containing the final answer and the sources used.
- `RefundDetails`: A model for the structured response format of refund-related inquiries.
- `CLASSIFIER_OUTPUT`: A model for the structured response format of the classifier agent, containing the category of the user query.
"""

# ──────────────────────────────────────────────
# Common structured output schemas
# ──────────────────────────────────────────────

from typing import Literal, Optional, Union
from enum import Enum

from pydantic import BaseModel, Field


class NextAction(str, Enum):
    ASK_FOR_PHOTO = "ask_for_photo"
    START_RETURN = "start_return"
    ESCALATE_TO_HUMAN = "escalate_to_human"
    WAIT_FOR_USER = "wait_for_user"
    NONE = "none"


class SourceItem(BaseModel):
    """Single source reference"""

    source: str = Field(default_factory=str, description="Document name or filename")
    page: Optional[int] = Field(None, description="Page number if available")
    excerpt: Optional[str] = Field(
        None, description="Short relevant excerpt (max 200–300 chars)"
    )


class Inquiry(BaseModel):
    """
    Structured response format for general inquiries (non-refund related). Contains the final answer and the sources used to arrive at that answer.
    """

    answer: str = Field(
        default_factory=str,
        description="The final answer to the customer's query, based on the tools used and information available.",
    )
    sources: list[SourceItem] = Field(
        default_factory=list,
        description="References to the documents or sections used to form the answer.",
    )


class RefundDetails(BaseModel):
    """
    Structured response format for refund-related inquiries. Contains the final answer, order details, refund amounts, and eligibility reasons.
    """

    answer: str = Field(
        default_factory=str,
        description="The final answer to the customer's query, based on the tools used and information available.",
    )
    order: str = Field(
        default_factory=str,
        description="The order ID related to the customer's query.",
    )
    original_amount: float = Field(
        default_factory=float,
        description="The original price of the order in Euro before any refunds.",
    )
    refund_amount: float = Field(
        default_factory=float,
        description="The amount to be refunded to the customer in Euro.",
    )
    eligibility_reason: str = Field(
        default_factory=str,
        description="Why the user is or is not eligible for a refund.",
    )
    next_action: NextAction = Field(
        default=NextAction.NONE,
        description="Recommend next step for the conversation.",
    )


class CLASSIFIER_OUTPUT(BaseModel):
    """
    Structured response format for the classifier agent. Contains the category of the user query.
    """

    category: Literal["order", "general"] = Field(
        default_factory=str,
        description=(
            "The category of the user query, which can be one of the following: 'order', "
            "'general'."
        ),
    )
