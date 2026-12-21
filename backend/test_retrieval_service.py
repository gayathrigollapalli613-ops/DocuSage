from app.core.database import SessionLocal
from app.services.database_service import get_document_chunks


db = SessionLocal()

try:
    document_id = int(input("Enter your document ID: "))
    owner_id = input("Enter your Clerk user ID: ")

    chunks = get_document_chunks(
        db=db,
        document_id=document_id,
        owner_id=owner_id
    )

    if not chunks:
        print("No document chunks found or document not accessible.")
    else:
        print(f"\nRetrieved {len(chunks)} chunks.")

        for chunk in chunks:
            print(f"\nChunk {chunk.chunk_index}:")
            print(chunk.content[:200])

finally:
    db.close()