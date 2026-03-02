"""
File: subagents.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This module defines the sub-agents used in the customer support chatbot application.
It creates two agents: RAG_AGENT for handling retrieval-augmented generation tasks and ORDER_AGENT for managing order-related inquiries.
Each agent is configured with a specific model, system prompt, set of tools, and response format.

Requirements
---------
- langchain
"""

from langchain.agents import create_agent

from tool_helpers import (
    RAG_TOOLS,
    ORDER_TOOLS,
)
from config import RAG_MODEL, ORDER_MODEL
from response_format import Inquiry, RefundDetails
from prompts import RAG_SYSTEM_PROMPT, ORDER_SYSTEM_PROMPT

RAG_AGENT = create_agent(
    model=RAG_MODEL,
    system_prompt=RAG_SYSTEM_PROMPT,
    tools=RAG_TOOLS,
    response_format=Inquiry,
).with_config(
    {
        "recursion_limit": 50,
    }
)

ORDER_AGENT = create_agent(
    model=ORDER_MODEL,
    system_prompt=ORDER_SYSTEM_PROMPT,
    tools=ORDER_TOOLS,
    response_format=RefundDetails,
).with_config(
    {
        "recursion_limit": 50,
    }
)
