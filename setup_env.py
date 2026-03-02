"""
File: setup_env.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This module is responsible for setting up the environment variables required for the application, particularly for LangSmith tracing.
It includes functions to enable tracing and to generate configuration for LangSmith based on a given thread ID.

Functions
---------
- setup_langsmith(): Sets up the environment variables for LangSmith tracing.
- get_langsmith_config(thread_id: str): Generates a configuration dictionary for LangSmith based on the provided thread ID.
"""

import os
import uuid

# ──────────────────────────────────────────────
# LangSmith / LangChain tracing (enable early!)
# ──────────────────────────────────────────────


def setup_langsmith():
    """
    Sets up the environment variables for LangSmith tracing.

    Args:
        None

    Returns:
        None
    """
    os.environ["LANGSMITH_TRACING"] = "true"
    os.environ["LANGSMITH_API_KEY"] = ""  # Set your LangSmith API key here

    os.environ["LANGSMITH_PROJECT"] = "Customer Support Chatbot"


def get_langsmith_config(thread_id: str):
    """
    Generates a configuration dictionary for LangSmith based on the provided thread ID.

    Args:
        thread_id (str): The unique identifier for the conversation thread.

    Returns:
        dict: A configuration dictionary containing configurable parameters, tags, and metadata for LangSmith tracing.
    """
    return {
        "configurable": {"thread_id": thread_id or str(uuid.uuid4())},
        "tags": ["v1", "customer-support"],
        "metadata": {
            "app_version": "0.1",
            "injection_check": "",
            "query_type": "",
        },
    }
