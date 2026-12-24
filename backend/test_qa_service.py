import os
from app.core.database import SessionLocal
from app.services.qa_service import answer_document_question


db = SessionLocal()

try:
    document_id = 10120001
    owner_id = os.getenv("TEST_OWNER_ID")
    if not owner_id:
        raise ValueError("TEST_OWNER_ID is not configured in the .env file.")

    question = "What is DocuSage?"

    result = answer_document_question(
        db=db,
        document_id=document_id,
        owner_id=owner_id,
        question=question,
        top_k=3
    )

    print("\nQuestion:", question)

    print("\nGemini Answer:")
    print(result["answer"])

    print("\nSupporting Sources:")

    for source in result["sources"]:
        print(f"\nChunk {source['chunk_index']}:")
        print(source["content"][:300])

finally:
    db.close()