from fastapi import (
    APIRouter,
    File,
    HTTPException,
    UploadFile,
    status
)

from app.core.config import settings

from app.services.document_service import (
    extract_text,
    EmptyDocumentError,
    InvalidDocumentError,
    UnsupportedDocumentTypeError
)


router = APIRouter()

# Maximum upload size: 10 MB
MAX_UPLOAD_SIZE = 10 * 1024 * 1024


# Root endpoint
@router.get("/")
def home():
    return {
        "message": "Welcome to DocuSage API!",
        "status": "running"
    }


# Health check endpoint
@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }


# Document upload endpoint
@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    try:
        # Read the uploaded file (maximum 10 MB + 1 byte)
        file_content = await file.read(MAX_UPLOAD_SIZE + 1)

        # Validate file size
        if len(file_content) > MAX_UPLOAD_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail="File size exceeds the maximum allowed limit of 10 MB."
            )

        # Extract document text
        extracted_text = extract_text(
            file.filename or "",
            file_content
        )

        # Return extracted information
        return {
            "filename": file.filename,
            "extracted_text": extracted_text,
            "character_count": len(extracted_text)
        }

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