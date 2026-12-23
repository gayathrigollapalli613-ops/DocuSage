from sqlalchemy import (
    Column,
    ForeignKey,
    Integer,
    String,
    Text,
    TIMESTAMP,
    UniqueConstraint,
    text
)

from sqlalchemy.dialects.mysql import BIGINT, INTEGER, LONGTEXT
from sqlalchemy.orm import relationship

from app.core.database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(
        BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True
    )

    filename = Column(String(255), nullable=False)

    file_type = Column(String(10), nullable=False)

    file_size_bytes = Column(
        BIGINT(unsigned=True),
        nullable=False,
        server_default=text("0")
    )

    extracted_text = Column(LONGTEXT, nullable=False)

    character_count = Column(
        INTEGER(unsigned=True),
        nullable=False,
        server_default=text("0")
    )

    chunk_count = Column(
        INTEGER(unsigned=True),
        nullable=False,
        server_default=text("0")
    )

    storage_key = Column(String(512), nullable=True)

    owner_id = Column(String(128), nullable=True)

    created_at = Column(
        TIMESTAMP,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )

    updated_at = Column(
        TIMESTAMP,
        nullable=False,
        server_default=text(
            "CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"
        )
    )

    # One document can have many chunks
    chunks = relationship(
        "DocumentChunk",
        back_populates="document",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    __table_args__ = (
        UniqueConstraint(
            "document_id",
            "chunk_index",
            name="uq_document_chunk"
        ),
    )

    id = Column(
        BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True
    )

    document_id = Column(
        BIGINT(unsigned=True),
        ForeignKey("documents.id", ondelete="CASCADE"),
        nullable=False
    )

    chunk_index = Column(
        INTEGER(unsigned=True),
        nullable=False
    )

    content = Column(Text, nullable=False)
    embedding = Column(LONGTEXT, nullable=True)
    created_at = Column(
        TIMESTAMP,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )

    # Each chunk belongs to one document
    document = relationship(
        "Document",
        back_populates="chunks"
    )