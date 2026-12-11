
from fastapi import FastAPI
from app.core.config import settings


# Create the FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION
)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to DocuSage API!",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }
