"""
File: retriever.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This file defines the retriever component of the application, which is responsible for loading documents, splitting them into manageable chunks, creating a vector store for efficient
retrieval, and providing a retriever interface that can be used by agents to fetch relevant information based on user queries.

Functions
----------
- `get_retriever()`: Loads the PDF document, splits it into chunks, creates a vector store, and returns a retriever interface for fetching relevant information based on user queries.

Requirements
------------
- langchain_community
- langchain_text_splitters
- langchain_core
"""

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore

from config import (
    PRIVACY_PDF,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    RETRIEVER_K,
    RETRIEVER_SEARCH_TYPE,
    EMBEDDING,
)


def get_retriever():
    """
    Loads the PDF document, splits it into chunks, creates a vector store, and returns a retriever interface for fetching relevant information based on user queries.

    Args:
        None

    Returns:
        retriever: A retriever interface that can be used to fetch relevant information based on user queries.
    """
    # load
    docs = PyPDFLoader(PRIVACY_PDF).load()

    # split
    splits = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    ).split_documents(docs)

    # vector store
    vector_store = InMemoryVectorStore.from_documents(
        splits,
        embedding=EMBEDDING,
    )

    # retriever
    retriever = vector_store.as_retriever(
        search_type=RETRIEVER_SEARCH_TYPE,  # Configurable parameter
        search_kwargs={"k": RETRIEVER_K},  # Configurable parameter
    )

    return retriever
