
import json
import logging

from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models import DocumentChunk
from app.services.embedding_service import embedding_service


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def backfill_embeddings(db: Session) -> int:
    pending_chunks = (
        db.query(DocumentChunk)
        .filter(DocumentChunk.embedding.is_(None))
        .order_by(DocumentChunk.id.asc())
        .all()
    )

    logger.info(
        "Found %s chunks without embeddings.",
        len(pending_chunks)
    )

    updated_count = 0

    try:
        for chunk in pending_chunks:
            embedding = embedding_service.generate_embedding(
                text=chunk.content,
                task_type="RETRIEVAL_DOCUMENT"
            )

            chunk.embedding = json.dumps(embedding)
            updated_count += 1

            logger.info(
                "Generated embedding for chunk ID %s.",
                chunk.id
            )

        db.commit()

        logger.info(
            "Successfully updated %s chunks.",
            updated_count
        )

        return updated_count

    except Exception:
        db.rollback()
        logger.exception("Embedding backfill failed.")
        raise


if __name__ == "__main__":
    db = SessionLocal()

    try:
        backfill_embeddings(db)
    finally:
        db.close()
