import json
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.models import Document, DocumentChunk
from app.services.embedding_service import embedding_service

def save_processed_document(
    db: Session,
    processing_result: dict[str, Any],
    file_size_bytes: int,
    owner_id: str | None = None,
    storage_key: str | None = None
) -> Document:
    """
    Save document metadata and all its chunks
    in a single database transaction.
    """

    # Validate basic input
    filename = processing_result.get("filename")
    extracted_text = processing_result.get("extracted_text")
    chunks = processing_result.get("chunks")

    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("A valid filename is required.")

    if not isinstance(extracted_text, str):
        raise ValueError("Extracted text must be a string.")

    if not isinstance(chunks, list):
        raise ValueError("Chunks must be provided as a list.")

    if file_size_bytes < 0:
        raise ValueError("File size cannot be negative.")

    # Prepare chunk records before starting the transaction
    prepared_chunks = []

    for chunk in chunks:
        if not isinstance(chunk, dict):
            raise ValueError("Each chunk must be a dictionary.")

        chunk_index = chunk.get("chunk_index")
        content = chunk.get("text")

        if (
            not isinstance(chunk_index, int)
            or isinstance(chunk_index, bool)
            or chunk_index < 0
        ):
            raise ValueError("Invalid chunk index.")

        if not isinstance(content, str):
            raise ValueError("Chunk content must be a string.")

        # Generate Gemini embedding for this chunk
        embedding = embedding_service.generate_embedding(
            text=content,
            task_type="RETRIEVAL_DOCUMENT"
        )

        prepared_chunks.append({
            "chunk_index": chunk_index,
            "content": content,
            "embedding": json.dumps(embedding)
        })

    # Identify the file extension
    file_type = Path(filename).suffix.lower().lstrip(".")

    # Create the document record
    document = Document(
        filename=filename,
        file_type=file_type,
        file_size_bytes=file_size_bytes,
        extracted_text=extracted_text,
        character_count=len(extracted_text),
        chunk_count=len(prepared_chunks),
        owner_id=owner_id,
        storage_key=storage_key
    )

    try:
        # Insert the document
        db.add(document)

        # Generate the document ID
        db.flush()

        # Prepare associated chunk records
        chunk_records = [
            DocumentChunk(
                document_id=document.id,
                chunk_index=chunk["chunk_index"],
                content=chunk["content"],
                embedding=chunk["embedding"]
            )
            for chunk in prepared_chunks
        ]

        # Insert all chunks
        db.add_all(chunk_records)

        # Save everything permanently
        db.commit()

        # Refresh the document from the database
        db.refresh(document)

        return document

    except Exception:
        # Undo all changes if anything fails
        db.rollback()
        raise
    
def get_document_chunks(
    db: Session,
    document_id: int,
    owner_id: str
) -> list[DocumentChunk]:
    """
    Retrieve chunks belonging to a document
    owned by the authenticated user.
    """

    return (
        db.query(DocumentChunk)
        .join(Document, Document.id == DocumentChunk.document_id)
        .filter(
            Document.id == document_id,
            Document.owner_id == owner_id
        )
        .order_by(DocumentChunk.chunk_index.asc())
        .all()
    )
    