from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# Find the DocuSage project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    APP_NAME: str = "DocuSage API"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "AI-Powered Research & Knowledge Assistant"
    GEMINI_API_KEY: str = ""

    # Configuration for reading environment variables
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


# Create the settings object
settings = Settings()