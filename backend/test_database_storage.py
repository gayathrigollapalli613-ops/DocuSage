from uuid import uuid4

from sqlalchemy.exc import IntegrityError

from app.core.database import SessionLocal
from app.models import Document
from app.services.database_service import save_processed_document
from app.services.processing_service import process_document


# Generate a unique test filename
filename = f"database_test_{uuid4().hex}.txt"

sample_text = (
    "DocuSage database persistence test. "
    "This verifies document and chunk storage. "
) * 30

file_content = sample_text.encode("utf-8")

# Process the sample document
result = process_document(
    filename,
    file_content,
    chunk_size=200,
    overlap=40
)

# --------------------------------------------------
# TEST 1: Save document and chunks
# --------------------------------------------------

with SessionLocal() as db:

    saved_document = save_processed_document(
        db=db,
        processing_result=result,
        file_size_bytes=len(file_content)
    )

    document_id = saved_document.id

    assert saved_document.filename == filename
    assert saved_document.character_count == len(
        result["extracted_text"]
    )

    assert saved_document.chunk_count == len(
        result["chunks"]
    )

print("Passed: Document and chunks saved successfully")


# --------------------------------------------------
# TEST 2: Retrieve document in a new session
# --------------------------------------------------

with SessionLocal() as db:

    retrieved_document = db.get(Document, document_id)

    assert retrieved_document is not None
    assert retrieved_document.filename == filename

    retrieved_chunks = sorted(
        retrieved_document.chunks,
        key=lambda chunk: chunk.chunk_index
    )

    assert len(retrieved_chunks) == len(result["chunks"])

    for index, chunk in enumerate(retrieved_chunks):
        assert chunk.chunk_index == index
        assert chunk.content == result["chunks"][index]["text"]

print("Passed: Document retrieved in a new session")
print("Passed: All associated chunks retrieved correctly")


# --------------------------------------------------
# TEST 3: Verify transaction rollback
# --------------------------------------------------

rollback_filename = f"rollback_test_{uuid4().hex}.txt"

invalid_result = {
    "filename": rollback_filename,
    "extracted_text": "Transaction rollback test",
    "chunks": [
        {"chunk_index": 0, "text": "First chunk"},
        {"chunk_index": 0, "text": "Duplicate chunk index"}
    ]
}

try:
    with SessionLocal() as db:
        save_processed_document(
            db=db,
            processing_result=invalid_result,
            file_size_bytes=100
        )

except IntegrityError:
    print("Passed: Duplicate chunk index rejected")

else:
    raise AssertionError("Duplicate chunk index was accepted!")


# Verify that the document was also rolled back
with SessionLocal() as db:

    document = (
        db.query(Document)
        .filter_by(filename=rollback_filename)
        .first()
    )

    assert document is None

print("Passed: Transaction rollback verified")


# --------------------------------------------------
# TEST 4: Clean up successful test record
# --------------------------------------------------

with SessionLocal() as db:

    document = db.get(Document, document_id)

    if document is not None:
        db.delete(document)
        db.commit()

print("Passed: Test document cleaned up")

print("\nAll database storage tests passed!")