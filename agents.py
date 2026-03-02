"""
File: agents.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This file defines the agents used in the application, including their configurations.

Requirements:
------
- langchain
- langgraph
"""

from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import SummarizationMiddleware

from config import MAIN_MODEL, SUMMARIZER_MODEL, RAG_MODEL, ORDER_MODEL
from prompts import (
    MAIN_SYSTEM_PROMPT,
    RAG_SYSTEM_PROMPT,
    ORDER_SYSTEM_PROMPT,
    GUARDRAIL_SYSTEM_PROMPT,
)
from response_format import CLASSIFIER_OUTPUT, RefundDetails, Inquiry
from tool_helpers import RAG_TOOLS, ORDER_TOOLS, ask_for_more_info


CLASSIFIER_AGENT = create_agent(
    model=MAIN_MODEL,
    system_prompt=MAIN_SYSTEM_PROMPT,
    tools=[ask_for_more_info],
    checkpointer=InMemorySaver(),
    response_format=ToolStrategy(CLASSIFIER_OUTPUT),
    middleware=[
        SummarizationMiddleware(
            model=SUMMARIZER_MODEL,
            messages_to_keep=5,
        ),
    ],
    # debug=True,
).with_config(
    {
        "recursion_limit": 50,
    }
)  # This agent is responsible for classifying the user's query to call Order agent or RAG Agent.

RAG_AGENT = create_agent(
    model=RAG_MODEL,
    system_prompt=RAG_SYSTEM_PROMPT,
    tools=RAG_TOOLS,
    response_format=Inquiry,
    checkpointer=InMemorySaver(),
).with_config(
    {
        "recursion_limit": 50,
    }
)  # This agent is responsible for retrieving relevant information based on the user's query from a knowledge base.

ORDER_AGENT = create_agent(
    model=ORDER_MODEL,
    system_prompt=ORDER_SYSTEM_PROMPT,
    tools=ORDER_TOOLS,
    checkpointer=InMemorySaver(),
    response_format=RefundDetails,
    # debug=True,
).with_config(
    {
        "recursion_limit": 50,
    }
)  # This agent is responsible for handling order-related queries, such as refund requests, by retrieving order details and applying refund policies.

GUARDRAIL_AGENT = create_agent(
    model=MAIN_MODEL,
    system_prompt=GUARDRAIL_SYSTEM_PROMPT,
    # response_format=ToolStrategy(GuardrailOutput),
    # debug=True,
).with_config(
    {
        "recursion_limit": 5,
    }
)  # This agent is responsible for checking if the user's query tires to inject the sytsem prompt.
