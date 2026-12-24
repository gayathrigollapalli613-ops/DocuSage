import os

from app.core.database import SessionLocal
from app.services.retrieval_service import retrieve_relevant_chunks


db = SessionLocal()

try:
    document_id = 10120001
    owner_id = os.getenv("TEST_OWNER_ID")
    if not owner_id:
        raise ValueError("TEST_OWNER_ID is not configured in the .env file.")

    question = "How does DocuSage process uploaded documents?"

    relevant_chunks = retrieve_relevant_chunks(
        db=db,
        document_id=document_id,
        owner_id=owner_id,
        question=question,
        top_k=3
    )

    print(f"\nQuestion: {question}")
    print(f"Relevant chunks found: {len(relevant_chunks)}")

    for chunk in relevant_chunks:
        print(f"\nChunk index: {chunk.chunk_index}")
        print(f"Content: {chunk.content[:300]}")

finally:
    db.close()