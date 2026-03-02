"""
File: tool_helpers.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This module defines the tools used in the customer support chatbot application. It includes functions for searching the knowledge base, retrieving order status,
checking refund eligibility, calculating refund amounts, and asking for more information from the user. Each function is decorated with the @tool decorator from LangChain
to enable integration with the chatbot's tool system.

Functions
---------
- search_knowledge_base(query: str) -> str: Retrieves information from the vector store based on the user's query.
- get_order_status(order_id: str) -> str: Retrieves the current status of a specific customer order based on the provided order ID.
- check_refund_eligibility(order_id: str, reason: str) -> str: Checks if an order is eligible for a refund based on the provided reason.
- calculate_refund_amount(order_id: str) -> str: Calculates the refund amount based on the original price and the number of days since the purchase was made.
- record_refund_request(order_id: str, reason: str, refund_amount: float) -> str: Records the refund request in the database after confirming eligibility and calculating the refund amount.
- ask_for_more_info(question: str) -> str: Asks the user for more information when the provided details are insufficient.

Requirements
---------
- langchain
"""

import logging
from datetime import datetime
import uuid

from langchain.tools import tool

import db
from retriever import get_retriever
from utils import format_docs, save_db

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


@tool
def search_knowledge_base(query: str) -> str:
    """Retrieves information from the vector store. Use this for general privacy or policy questions."""
    retriever = get_retriever()
    docs = retriever.invoke(query)
    information = format_docs(docs)
    metadata = "\n".join(
        f"Source: {doc.metadata['source']}, Page: {doc.metadata['page']}, Excerpt: {doc.metadata.get('excerpt', '')}"
        for doc in docs
    )

    results = f"Information: \n{information} \n\nMetadata:\n{metadata}"

    return results


@tool
def get_order_status(order_id: str) -> str:
    """
    Retrieves the current status of a specific customer order. Input must be a valid order ID (e.g. ABC123, ORD-4567). Returns status and estimated delivery time. Use this only when the user provides an order ID.
    """
    logger.info(
        f"Retrieving order status for order ID: {order_id}"
    )  # Debugging statement to verify order ID input
    items = db.ORDERS_LIST.get(order_id)["items"]

    items = [
        {"product name": item["name"], "quantity": item["quantity"]} for item in items
    ]
    status = db.ORDERS_LIST.get(order_id)["status"]
    logger.info(
        f"Retrieved order status for {order_id}: {status}"
    )  # Debugging statement to verify order status retrieval
    if status == "delivered":
        return f"The status of order {order_id} for items {items} is {status}."
    elif status in ["shipped", "processing", "pending"]:
        return f"The status of order {order_id} for items {items} is {status}. Please request the refund when the order is delivered."
    elif status in ["cancelled", "failed"]:
        return f"The status of order {order_id} is {status}. You can only request a refund for orders that are completed and delivered."


@tool
def check_refund_eligibility(order_id: str, reason: str) -> str:
    """Checks if an order is eligible for a refund based on the provided reason."""
    return f"Order {order_id} is eligible for a refund due to: {reason}."


@tool
def calculate_refund_amount(order_id: str) -> str:
    """Calculates how much money the customer should get back based on the original price and how many days ago the purchase was made. Input: order_id Use this after confirming eligibility with check_refund_eligibility."""
    today_date = datetime.now().date()
    order = db.ORDERS_LIST.get(order_id, None)
    if not order:
        return f"Order {order_id} not found."
    order_date = order.get("created_at", None)
    try:
        order_date = datetime.fromisoformat(
            order_date.replace("Z", "+00:00")
        ).date()  # Convert order_date to a date object
    except Exception as e:
        return f"Error parsing order date for {order_id}: \n{str(e)}"

    days_since_purchase = (today_date - order_date).days
    original_price = order.get("total_amount", 0.0)
    if days_since_purchase <= 30:
        refund = original_price
    elif days_since_purchase <= 60:
        refund = original_price * 0.8
    else:
        refund = 0.0
    return f"The refund amount is: ${refund:.2f}."


@tool()
def record_refund_request(order_id: str, reason: str, refund_amount: float) -> str:
    """Records the refund request in the database after confirming eligibility and calculating the refund amount."""
    refund_id = f"rf_{uuid.uuid4().hex}"  # Generate a unique refund ID using UUID
    refund_request = db.REFUNDS_LIST
    refund_request[refund_id] = {
        "refund_id": refund_id,
        "order_id": order_id,
        "reason": reason,
        "refund_amount": refund_amount,
        "status": "recorded",
        "requested_at": datetime.now().isoformat(),
    }
    save_db(
        refund_request, "data/db/refunds.jsonl"
    )  # Save the updated refunds database

    return f"Refund request for order {order_id} has been recorded with refund ID {refund_id}. Reason: {reason}. Refund Amount: ${refund_amount:.2f}."


@tool(
    return_direct=True,
)
def ask_for_more_info(question: str) -> str:
    """Asks the user for more information when the provided details are insufficient."""
    return question


RAG_TOOLS = [
    search_knowledge_base,
]

ORDER_TOOLS = [
    get_order_status,
    check_refund_eligibility,
    calculate_refund_amount,
    ask_for_more_info,
    record_refund_request,
]
