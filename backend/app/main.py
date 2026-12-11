from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import router


# Create the FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION
)


# Register the API router
app.include_router(router)