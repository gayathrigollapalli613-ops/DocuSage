from sqlalchemy import inspect

from app.core.database import engine, Base
from app.models import Document, DocumentChunk


try:
    inspector = inspect(engine)

    # Verify both database tables
    tables = inspector.get_table_names()

    assert "documents" in tables
    assert "document_chunks" in tables

    # Verify that Python models are registered
    assert "documents" in Base.metadata.tables
    assert "document_chunks" in Base.metadata.tables

    # Verify document columns
    document_columns = {
        column["name"]
        for column in inspector.get_columns("documents")
    }

    expected_document_columns = {
        "id",
        "filename",
        "file_type",
        "file_size_bytes",
        "extracted_text",
        "character_count",
        "chunk_count",
        "storage_key",
        "owner_id",
        "created_at",
        "updated_at"
    }

    assert expected_document_columns.issubset(document_columns)

    # Verify chunk columns
    chunk_columns = {
        column["name"]
        for column in inspector.get_columns("document_chunks")
    }

    expected_chunk_columns = {
        "id",
        "document_id",
        "chunk_index",
        "content",
        "embedding",
        "created_at"
    }

    assert expected_chunk_columns.issubset(chunk_columns)

    # Verify foreign key
    foreign_keys = inspector.get_foreign_keys("document_chunks")

    assert any(
        fk["referred_table"] == "documents"
        and fk["constrained_columns"] == ["document_id"]
        and fk["referred_columns"] == ["id"]
        for fk in foreign_keys
    )

    print("Database model verification successful!")
    print("Documents model: Verified")
    print("DocumentChunk model: Verified")
    print("Database columns: Verified")
    print("Foreign key relationship: Verified")

finally:
    engine.dispose()