
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="DocuSage API",
    description="AI-Powered Research & Knowledge Assistant",
    version="1.0.0"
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
        "application": "DocuSage"
    }
