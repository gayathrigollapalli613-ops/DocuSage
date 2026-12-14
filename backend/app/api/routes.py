from fastapi import (
    APIRouter,
    File,
    HTTPException,
    UploadFile,
    status
)

from app.core.config import settings

from app.services.document_service import (
    EmptyDocumentError,
    InvalidDocumentError,
    UnsupportedDocumentTypeError
)

from app.services.processing_service import process_document


router = APIRouter()

# Maximum upload size: 10 MB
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


@router.post(
    "/documents/upload",
    responses={
        400: {"description": "Uploaded document is empty."},
        413: {"description": "File exceeds the 10 MB limit."},
        415: {"description": "Unsupported document type."},
        422: {"description": "Invalid document content."}
    }
)
async def upload_document(file: UploadFile = File(...)):

    try:
        # Read at most 10 MB plus one byte
        file_content = await file.read(MAX_UPLOAD_SIZE + 1)

        # Check file size
        if len(file_content) > MAX_UPLOAD_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail="File size exceeds the maximum allowed limit of 10 MB."
            )

        # Extract text and create indexed chunks
        result = process_document(
            filename=file.filename or "",
            file_content=file_content
        )

        return result

    except EmptyDocumentError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

    except UnsupportedDocumentTypeError as error:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=str(error)
        )

    except InvalidDocumentError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error)
        )

    finally:
        await file.close()