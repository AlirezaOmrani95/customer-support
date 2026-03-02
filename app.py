"""
File: app.py
Author: Ali Reza (Aro) Omrani
Email: alireza.omrani@hotmail.com

Description
-----------
This file contains the main application code for a customer support chatbot built using Chainlit.
The chatbot classifies user queries, retrieves relevant information, and handles order-related requests while ensuring input safety through a guardrail agent.

Functions
---------
- start(): Initializes the chat session and sends a welcome message to the user.
- handle_message(message: cl.Message): Handles incoming messages from the user.

Requirements
------------
- chainlit
"""

import logging
import os
import uuid

os.environ["CHAINLIT_AUTH_SECRET"] = ""  # or any dummy value
os.environ["LITERAL_API_KEY"] = ""

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

import chainlit as cl

from agents import CLASSIFIER_AGENT, GUARDRAIL_AGENT
from router import CATEGORIES_TO_HANDLERS
from setup_env import get_langsmith_config, setup_langsmith
from utils import remove_think_tags

setup_langsmith()


@cl.on_chat_start
async def start():
    """
    This function is called when a new chat session starts. It initializes the user session by setting a unique thread ID and sends a welcome message to the user.

    Returns:
        None
    """
    cl.user_session.set("thread_id", str(uuid.uuid4()))
    print(f"Thread ID set: {cl.user_session.get('thread_id')}")
    await cl.Message(
        content="Welcome to the customer support chat! How can I assist you today?"
    ).send()


@cl.on_message
async def handle_message(message: cl.Message):
    """
    This function is called whenever a new message is received from the user. It performs the following steps:
    1. Retrieves the user's input from the message.
    2. Gets the LangSmith configuration for the current thread to ensure that all agent interactions are properly logged and traceable.
    3. Uses the GUARDRAIL_AGENT to check if the user's input contains any unsafe content. If the input is deemed unsafe, a polite rejection message is sent back to the user, and further processing is stopped.
    4. If the input is safe, the CLASSIFIER_AGENT is invoked to classify the user's query into a specific category (e.g., general inquiry, order-related query).
    5. Based on the category returned by the classifier agent, the appropriate handler function is called to process the query and generate a response.
    6. The response is then sent back to the user, along with any relevant source information if applicable.

    Args:
        message (cl.Message): The message object containing the user's input.

    Returns:
        None
    """
    user_input = message.content
    config = get_langsmith_config(thread_id=cl.user_session.get("thread_id"))

    logger.info("Query injection check.\n")

    injection_result = await GUARDRAIL_AGENT.ainvoke(
        {"messages": [("user", user_input)]}, config=config
    )

    config["metadata"]["injection_check"] = remove_think_tags(
        injection_result["messages"][-1].text.lower()
    )  # Store the result of the injection check in metadata for better traceability and debugging

    if injection_result["messages"][-1].text.lower() == "reject":
        # If the guardrail agent determines that the input is unsafe, we send a polite rejection message to the user and stop further processing.
        await cl.Message(
            content="Sorry, I cannot process that request. It appears to contain unsafe content. Please try a different question."
        ).send()
        return
    logger.info("\nQuery initial evaluation.\n")
    try:
        classifier_result = await CLASSIFIER_AGENT.ainvoke(
            {"messages": [("user", user_input)]}, config=config
        )
    except Exception as e:
        await cl.Message(
            content=f"Error during query classification: {str(e)}. Please try again."
        ).send()
        return

    try:
        config["metadata"]["query_type"] = classifier_result[
            "structured_response"
        ].category  # Store the query category in metadata for better traceability and debugging
        handler = CATEGORIES_TO_HANDLERS.get(
            classifier_result["structured_response"].category
        )
        if handler:
            response = await handler(user_input, config)

            if response["type"] == "general":
                # Answering general queries
                source_elements = []
                for src in response[
                    "sources"
                ]:  # Loop through sources to create elements for the response
                    source_elements.append(
                        cl.Text(
                            name=f"{str(src.source)} - page: {str(src.page)}",
                            content=src.excerpt or "",
                        )
                    )
                await cl.Message(
                    content=response["answer"], elements=source_elements
                ).send()
            elif response["type"] == "order":
                # Answering order-related queries
                order_details = response.get("order_details", "")
                # await cl.Message(content=order_details).send()
                await cl.Message(content=response["answer"]).send()
            elif response["type"] == "plain text":
                await cl.Message(content=response["answer"]).send()
            else:
                await cl.Message(
                    content=f"ERROR: Unknown response type returned by handler: {response['type']}"
                ).send()
        else:
            await cl.Message(
                content="ERROR: Unknown category returned by classifier agent."
            ).send()
            return
    except Exception as e:
        await cl.Message(
            content=f"Error during task handling: {str(e)}. Please try again."
        ).send()
        return
