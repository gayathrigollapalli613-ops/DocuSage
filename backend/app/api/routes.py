from fastapi import APIRouter
from app.core.config import settings


# Create an API router
router = APIRouter()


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