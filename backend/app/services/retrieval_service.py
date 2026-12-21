import re

from sqlalchemy.orm import Session

from app.services.database_service import get_document_chunks


def retrieve_relevant_chunks(
    db: Session,
    document_id: int,
    owner_id: str,
    question: str,
    top_k: int = 3
) -> list:
    """
    Retrieve the most relevant chunks
    based on keyword matching.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    chunks = get_document_chunks(
        db=db,
        document_id=document_id,
        owner_id=owner_id
    )

    question_words = set(
        re.findall(r"\b\w+\b", question.lower())
    )

    scored_chunks = []

    for chunk in chunks:
        chunk_words = set(
            re.findall(r"\b\w+\b", chunk.content.lower())
        )

        score = len(question_words.intersection(chunk_words))

        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        chunk
        for score, chunk in scored_chunks[:top_k]
    ]