"""
file: config.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
The file contains all the configuration constants for the project. This includes the LLM and embedding model configurations, paths to data files, and constants for the retriever.

Requirements
---------
- langchain_ollama
"""

from langchain_ollama import ChatOllama, OllamaEmbeddings


# ──────────────────────────────────────────────
# LLM & Embedding configuration
# ──────────────────────────────────────────────

MAIN_LLM_MODEL_NAME = "qwen3:4b"
LLM_MODEL_NAME = "qwen3:8b"
EMBEDDING_MODEL_NAME = "nomic-embed-text:latest"
TEMPERATURE = 0.0


MAIN_MODEL = ChatOllama(
    model=MAIN_LLM_MODEL_NAME,
    temperature=TEMPERATURE,
)
GUARDRAIL_MODEL = ChatOllama(model=MAIN_LLM_MODEL_NAME, temperature=TEMPERATURE)
RAG_MODEL = ChatOllama(model=LLM_MODEL_NAME, temperature=TEMPERATURE)
ORDER_MODEL = ChatOllama(model=LLM_MODEL_NAME, temperature=TEMPERATURE)
SUMMARIZER_MODEL = ChatOllama(model=LLM_MODEL_NAME, temperature=TEMPERATURE)

EMBEDDING = OllamaEmbeddings(model=EMBEDDING_MODEL_NAME)

# ──────────────────────────────────────────────
# Paths
# ──────────────────────────────────────────────

DATA_DIR = "data/rag/"
PRIVACY_PDF = f"{DATA_DIR}/Amazon privacy.pdf"


# ──────────────────────────────────────────────
# Retriever Constants
# ──────────────────────────────────────────────

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 300
RETRIEVER_K = 3
RETRIEVER_SEARCH_TYPE = "mmr"
