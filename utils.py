"""
File: utils.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This module contains utility functions for the customer support chatbot application. It includes functions for formatting retrieved documents and removing specific tags from content.
These utilities are used across various components of the application to ensure consistent data processing and presentation.

Functions
---------
- format_docs(docs) -> str: Formats a list of retrieved documents into a single string for display.
- remove_think_tags(content: str) -> str: Removes <think>...</think> tags from a given string.
"""

import json
import re


def format_docs(docs) -> str:
    """
    Format retrieved document into a single string.

    Args:
        docs: A list of retrieved documents, where each document has a 'page_content' attribute

    Returns:
        A formatted string containing the content of all retrieved documents, separated by a delimiter.
    """
    return "\n---\n".join([doc.page_content for doc in docs])


def remove_think_tags(content: str) -> str:
    """
    Remove <think>...</think> tags from the content.

    Args:
        content: A string that may contain <think>...</think> tags.

    Returns:
        A string with all <think>...</think> tags and their content removed.
    """
    return re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL).strip()


def save_db(db: dict, file_path: str) -> None:
    """
    Save a dictionary to a JSONL file.
    Args:
        db: A dictionary to be saved, where each key-value pair represents a record.
        file_path: The path to the JSONL file where the dictionary should be saved.

    Returns:
        None
    """
    with open(file_path, "w") as f:
        for record in db.values():
            f.write(json.dumps(record) + "\n")
