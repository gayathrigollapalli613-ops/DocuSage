
import json
import math

from sqlalchemy.orm import Session

from app.services.database_service import get_document_chunks
from app.services.embedding_service import embedding_service
from app.core.config import settings


def cosine_similarity(
    vector_a: list[float],
    vector_b: list[float]
) -> float:
    """
    Calculate cosine similarity between two vectors.
    """

    if len(vector_a) != len(vector_b):
        raise ValueError("Embedding dimensions do not match.")

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve_relevant_chunks(
    db: Session,
    document_id: int,
    owner_id: str,
    question: str,
    top_k: int = 3
) -> list:
    """
    Retrieve relevant document chunks using semantic similarity.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # Step 1: Retrieve chunks belonging to the authenticated user.
    chunks = get_document_chunks(
        db=db,
        document_id=document_id,
        owner_id=owner_id
    )

    # Step 2: Generate an embedding for the user's question.
    question_embedding = embedding_service.generate_embedding(
        text=question,
        task_type="RETRIEVAL_QUERY"
    )

    # Validate the generated question embedding
    if (
        not isinstance(question_embedding, list)
        or len(question_embedding) != embedding_service.OUTPUT_DIMENSIONS
    ):
        raise ValueError("Invalid question embedding dimensions.")

    if not all(
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        for value in question_embedding
    ):
        raise ValueError("Question embedding contains invalid values.")

    # Step 3: Compare the question against stored chunk embeddings.
    scored_chunks = []

    for chunk in chunks:

        if not chunk.embedding:
            continue

        try:
            chunk_embedding = json.loads(chunk.embedding)
        except (json.JSONDecodeError, TypeError):
            continue

        if (
            not isinstance(chunk_embedding, list)
            or len(chunk_embedding) != embedding_service.OUTPUT_DIMENSIONS
        ):
            continue

        # Ensure all embedding values are valid numbers.
        if not all(
            isinstance(value, (int, float))
            and math.isfinite(value)
            for value in chunk_embedding
        ):
            continue

        score = cosine_similarity(
            question_embedding,
            chunk_embedding
        )

        scored_chunks.append((score, chunk))

    # Keep only chunks that meet the minimum similarity threshold
    filtered_chunks = [
        (score, chunk)
        for score, chunk in scored_chunks
        if score >= settings.RETRIEVAL_SIMILARITY_THRESHOLD
    ]

    # Sort by similarity score, highest first
    filtered_chunks.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Return only the requested number of relevant chunks
    return [
        chunk
        for score, chunk in filtered_chunks[:top_k]
    ]