
import json
import os

from app.core.database import SessionLocal
from app.services.database_service import get_document_chunks
from app.services.embedding_service import embedding_service
from app.services.retrieval_service import cosine_similarity


DOCUMENT_ID = 10120001
OWNER_ID = os.getenv("TEST_OWNER_ID")

questions = [
    {
        "label": "Relevant",
        "text": "How does the application extract and split uploaded documents?"
    },
    {
        "label": "Relevant",
        "text": "How does DocuSage protect user accounts and documents?"
    },
    {
        "label": "Relevant",
        "text": "Which database and ORM does the application use?"
    },
    {
        "label": "Relevant",
        "text": "How are Gemini embeddings and cosine similarity used?"
    },
    {
        "label": "Relevant",
        "text": "Which technologies are used in the frontend?"
    },
    {
        "label": "Irrelevant",
        "text": "What is the company's annual revenue?"
    },
    {
        "label": "Irrelevant",
        "text": "Who is the company's CEO?"
    },
    {
        "label": "Irrelevant",
        "text": "What is the weather forecast for tomorrow?"
    },
    {
        "label": "Irrelevant",
        "text": "What is the population of Hyderabad?"
    },
    {
        "label": "Irrelevant",
        "text": "What is the stock market price today?"
    }
]

db = SessionLocal()

try:
    chunks = get_document_chunks(
        db=db,
        document_id=DOCUMENT_ID,
        owner_id=OWNER_ID
    )

    valid_chunks = []

    for chunk in chunks:
        if not chunk.embedding:
            continue

        try:
            vector = json.loads(chunk.embedding)

            if (
                isinstance(vector, list)
                and len(vector) == embedding_service.OUTPUT_DIMENSIONS
                and all(
                    isinstance(value, (int, float))
                    and __import__("math").isfinite(value)
                    for value in vector
                )
            ):
                valid_chunks.append((chunk, vector))

        except (json.JSONDecodeError, TypeError):
            continue

    print(f"\nTotal chunks: {len(chunks)}")
    print(f"Valid embeddings: {len(valid_chunks)}")

    for question in questions:
        question_embedding = embedding_service.generate_embedding(
            text=question["text"],
            task_type="RETRIEVAL_QUERY"
        )

        results = []

        for chunk, vector in valid_chunks:
            score = cosine_similarity(question_embedding, vector)
            results.append((score, chunk))

        results.sort(key=lambda item: item[0], reverse=True)

        print("\n" + "=" * 60)
        print(f"Category: {question['label']}")
        print(f"Question: {question['text']}")

        for score, chunk in results:
            print(f"\nChunk: {chunk.chunk_index}")
            print(f"Similarity: {score:.6f}")
            print(f"Content: {chunk.content[:180]}")

finally:
    db.close()