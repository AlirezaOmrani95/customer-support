"""
File: main.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This file contains the main entry point for the application, which handles user input, routes queries to the appropriate agents, and processes their responses.
This file is the same as app.py file, withouth any UI code, and is used for testing and debugging the code.
"""

import logging
import setup_env
import asyncio
import uuid

from utils import remove_think_tags

setup_env.setup_langsmith()

from agents import CLASSIFIER_AGENT, GUARDRAIL_AGENT
from router import CATEGORIES_TO_HANDLERS
from setup_env import get_langsmith_config, setup_langsmith

setup_langsmith()
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


async def main():

    config = get_langsmith_config(
        thread_id=str(uuid.uuid4())
    )  # Using a fixed thread ID for testing purposes
    try:
        while True:
            query = input("\nEnter your query:\n")

            logger.info("\nQuery injection check.\n")
            injection_result = await GUARDRAIL_AGENT.ainvoke(
                {"messages": [("user", query)]}, config=config
            )
            config["metadata"]["injection_check"] = remove_think_tags(
                injection_result["messages"][-1].text.lower()
            )
            if config["metadata"]["injection_check"] == "reject":
                raise ValueError(
                    "Sorry, I cannot process that request. It appears to contain unsafe content. Please try a different question."
                )

            logger.info("\nQuery evaluation.\n")
            try:
                classifer_result = await CLASSIFIER_AGENT.ainvoke(
                    {"messages": [("user", query)]}, config=config
                )
            except Exception as e:
                logger.error(f"Error in classifier agent: {e}")
                raise ValueError(
                    f"Error during query classification: {str(e)}. Please try again."
                )
            try:
                config["metadata"]["query_type"] = classifer_result[
                    "structured_response"
                ].category
                handler = CATEGORIES_TO_HANDLERS.get(
                    classifer_result["structured_response"].category
                )
                if handler:
                    response = await handler(query, config)
                    if response["type"] == "general":
                        print(
                            f"\nAnswer: {response['answer']}\nSources: {response['sources']}"
                        )
                    elif response["type"] == "order":
                        print(f"\n{response['answer']}")
                    elif response["type"] == "plain text":
                        print(f"\nAnswer: {response['answer']}")
                    else:
                        raise ValueError("ERROR: Unknown response type from handler.")
                else:
                    raise ValueError(
                        "ERROR: Unknown category returned by classifier agent."
                    )
            except Exception as e:
                raise ValueError(
                    f"Error during task handling: {str(e)}. Please try again."
                )

    except ValueError as e:
        print(f"Agent stopped: {e}")


if __name__ == "__main__":
    asyncio.run(main())
