"""
File: handlers.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This file contains the code for handling user queries by routing them to the appropriate agents and processing their responses.

Functions
---------
- handle_general(query: str, config: dict) -> str: Handles general queries by routing them to the RAG agent.
- handle_order(query: str, config: dict) -> str: Handles order-related queries by routing them to the Order agent.
"""

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

from agents import (
    RAG_AGENT,
    ORDER_AGENT,
)

from utils import remove_think_tags


async def handle_general(query: str, config: dict) -> str:
    """
    Handles general queries by routing them to the RAG agent.

    Args:
    -----
        query (str): The user's query.
        config (dict): Configuration dictionary containing any necessary settings for the agents.

    Returns:
    --------
        str: The response from the RAG agent.
    """
    logger.info("\nClassified as general query. Routing to RAG agent.\n")
    try:
        result = await RAG_AGENT.ainvoke({"messages": [("user", query)]}, config=config)
    except Exception as e:
        logger.error(f"Error during RAG agent invocation: {str(e)}")
        return "Sorry, there was an error processing your request on the RAG agent. Please try again later."
    if "structured_response" in result.keys():
        sources = result["structured_response"].sources

        return {
            "answer": result["structured_response"].answer,
            "sources": sources,
            "type": "general",
        }
    else:
        return {
            "answer": remove_think_tags(result["messages"][-1].content),
            "type": "plain text",
        }


async def handle_order(query: str, config: dict) -> str:
    """
    Handles order-related queries by routing them to the Order agent.

    Args:
    -----
        query (str): The user's query.
        config (dict): Configuration dictionary containing any necessary settings for the agents.

    Returns:
    --------
        str: The response from the Order agent.
    """
    logger.info("\nClassified as order query. Routing to Order agent.\n")
    try:
        result = await ORDER_AGENT.ainvoke(
            {"messages": [("user", query)]}, config=config
        )
    except Exception as e:
        logger.error(f"Error during Order agent invocation: {str(e)}")
        return "Sorry, there was an error processing your request on the Order agent. Please try again later."

    if "structured_response" in result.keys():

        order_details = (
            "Refund Details:\n"
            f"Order ID: {result['structured_response'].order}\n"
            f"Original Amount: {result['structured_response'].original_amount} Euro\n"
            f"Refund Amount: {result['structured_response'].refund_amount} Euro\n"
            f"Eligibility Reason: {result['structured_response'].eligibility_reason}\n"
        )
        return {
            "answer": result["structured_response"].answer,
            "order_details": order_details,
            "type": "order",
        }
    else:
        return {
            "answer": remove_think_tags(result["messages"][-1].content),
            "type": "plain text",
        }
