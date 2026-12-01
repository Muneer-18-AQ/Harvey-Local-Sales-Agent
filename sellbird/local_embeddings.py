"""Offline-only semantic embeddings for local prospect intelligence."""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_embedding_model() -> SentenceTransformer:
    """Load the previously downloaded model without network access."""
    return SentenceTransformer(
        MODEL_NAME,
        local_files_only=True,
        device="cpu",
    )


def encode_texts(texts: str | list[str]) -> np.ndarray:
    """Convert text into normalized local embedding vectors."""
    if isinstance(texts, str):
        texts = [texts]

    if not texts:
        return np.empty((0, 384), dtype=np.float32)

    return load_embedding_model().encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    )


def rank_similar_documents(query: str, documents: list[str]) -> list[dict]:
    """Rank locally supplied documents by cosine similarity."""
    if not documents:
        return []

    vectors = encode_texts([query, *documents])
    scores = vectors[1:] @ vectors[0]

    ranked = [
        {"document": document, "similarity": float(score)}
        for document, score in zip(documents, scores)
    ]

    return sorted(ranked, key=lambda item: item["similarity"], reverse=True)
