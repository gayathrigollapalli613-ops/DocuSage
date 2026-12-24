
from sqlalchemy import func

from app.core.database import SessionLocal
from app.models import Document, DocumentChunk

import os

OWNER_ID = os.getenv("TEST_OWNER_ID")

db = SessionLocal()

try:
    documents = (
        db.query(
            Document.id,
            Document.filename,
            Document.chunk_count,
            func.count(DocumentChunk.id).label("actual_chunks")
        )
        .outerjoin(
            DocumentChunk,
            Document.id == DocumentChunk.document_id
        )
        .filter(Document.owner_id == OWNER_ID)
        .group_by(
            Document.id,
            Document.filename,
            Document.chunk_count
        )
        .order_by(Document.id.desc())
        .all()
    )

    print("\nYour available evaluation documents:\n")

    for document in documents:
        print(f"Document ID: {document.id}")
        print(f"Filename: {document.filename}")
        print(f"Stored chunks: {document.chunk_count}")
        print(f"Actual chunks: {document.actual_chunks}")
        print("-" * 40)

finally:
    db.close()
