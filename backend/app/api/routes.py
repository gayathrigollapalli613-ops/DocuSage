import logging

from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    Query,
    UploadFile,
    status
)
from pydantic import BaseModel

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, selectinload

from app.core.config import settings
from app.core.database import get_db
from app.core.auth import get_current_user

from app.models import Document
from app.services.document_service import (
    EmptyDocumentError,
    InvalidDocumentError,
    UnsupportedDocumentTypeError
)

from app.services.processing_service import process_document
from app.services.database_service import save_processed_document
from app.services.qa_service import answer_document_question
from app.services.embedding_service import EmbeddingGenerationError

logger = logging.getLogger(__name__)

router = APIRouter()

class AskQuestionRequest(BaseModel):
    question: str

MAX_UPLOAD_SIZE = 10 * 1024 * 1024

@router.get("/")
def home():
    return {
        "message": "Welcome to DocuSage API!",
        "status": "running"
    }

@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }

# 1. Upload and permanently save a document
@router.post(
    "/documents/upload",
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"description": "Empty document"},
        413: {"description": "File exceeds 10 MB"},
        415: {"description": "Unsupported file type"},
        422: {"description": "Invalid document"},
        500: {"description": "Database storage failure"}
    }
)
async def upload_document(
    file: UploadFile = File(...),
    current_user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:
        file_content = await file.read(MAX_UPLOAD_SIZE + 1)

        if len(file_content) > MAX_UPLOAD_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size exceeds the maximum allowed limit of 10 MB."
            )

        # Extract text and create chunks
        result = process_document(
            filename=file.filename or "",
            file_content=file_content
        )

        # Save document and chunks in one transaction
        saved_document = save_processed_document(
            db=db,
            processing_result=result,
            file_size_bytes=len(file_content),
            owner_id=current_user_id
        )

        return {
            "message": "Document uploaded and saved successfully.",
            "document_id": saved_document.id,
            "filename": saved_document.filename,
            "file_type": saved_document.file_type,
            "character_count": saved_document.character_count,
            "chunk_count": saved_document.chunk_count
        }

    except EmptyDocumentError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except UnsupportedDocumentTypeError as error:
        raise HTTPException(status_code=415, detail=str(error))

    except InvalidDocumentError as error:
        raise HTTPException(status_code=422, detail=str(error))

    except EmbeddingGenerationError:
        logger.exception(
            "Embedding generation failed during document upload."
        )

        raise HTTPException(
            status_code=502,
            detail="Document embedding generation failed. Please try again."
        )
    except SQLAlchemyError:
        logger.exception("Database error while saving uploaded document.")

        raise HTTPException(
            status_code=500,
            detail="Document processing succeeded, but database storage failed."
        )

    finally:
        await file.close()

# 2. List saved documents
@router.get("/documents")
def list_documents(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    documents = (
        db.query(Document)
        .filter(Document.owner_id == current_user_id)
        .order_by(Document.created_at.desc(), Document.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    return {
        "items": [
            {
                "id": document.id,
                "filename": document.filename,
                "file_type": document.file_type,
                "file_size_bytes": document.file_size_bytes,
                "character_count": document.character_count,
                "chunk_count": document.chunk_count,
                "created_at": document.created_at
            }
            for document in documents
        ],
        "limit": limit,
        "offset": offset
    }

# 3. Retrieve one document and its chunks
@router.get("/documents/{document_id}")
def get_document(
    document_id: int,
    current_user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    document = (
        db.query(Document)
        .options(selectinload(Document.chunks))
        .filter(
            Document.id == document_id,
            Document.owner_id == current_user_id
        )
        .first()
    )

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    return {
        "id": document.id,
        "filename": document.filename,
        "file_type": document.file_type,
        "file_size_bytes": document.file_size_bytes,
        "extracted_text": document.extracted_text,
        "character_count": document.character_count,
        "chunk_count": document.chunk_count,
        "created_at": document.created_at,
        "chunks": [
            {
                "chunk_index": chunk.chunk_index,
                "content": chunk.content
            }
            for chunk in sorted(
                document.chunks,
                key=lambda item: item.chunk_index
            )
        ]
    }

# 4. Delete a document and its chunks
@router.delete("/documents/{document_id}")
def delete_document(
    document_id: int,
    current_user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    document = (
        db.query(Document)
        .filter(
            Document.id == document_id,
            Document.owner_id == current_user_id
        )
        .first()
    )

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    try:
        db.delete(document)
        db.commit()

        return {
            "message": "Document and associated chunks deleted successfully.",
            "document_id": document_id
        }

    except SQLAlchemyError:
        db.rollback()

        logger.exception("Database error while deleting document.")

        raise HTTPException(
            status_code=500,
            detail="Failed to delete document."
        )

# 5. Get authenticated user information    
@router.get("/auth/me")
def get_authenticated_user(
    current_user_id: str = Depends(get_current_user)
):
    return {
        "authenticated": True,
        "user_id": current_user_id
    }
# 6. Ask a question about an uploaded document
@router.post("/documents/{document_id}/ask")
def ask_document_question(
    document_id: int,
    request: AskQuestionRequest,
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Ask a question about an uploaded document.
    """

    # Step 1: Validate the question
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # Step 2: Verify document ownership
    document = (
        db.query(Document)
        .filter(
            Document.id == document_id,
            Document.owner_id == current_user
        )
        .first()
    )

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    # Step 3: Generate an answer using the QA service
    try:
        result = answer_document_question(
            db=db,
            document_id=document_id,
            owner_id=current_user,
            question=request.question
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        logging.exception(
            "Failed to generate document answer."
        )

        raise HTTPException(
            status_code=502,
            detail="Unable to generate an answer right now. Please try again."
        )