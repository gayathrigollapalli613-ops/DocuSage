from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Find the DocuSage project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]

class Settings(BaseSettings):

    # Application settings
    APP_NAME: str = "DocuSage API"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "AI-Powered Research & Knowledge Assistant"

    # Gemini configuration
    GEMINI_API_KEY: str | None = None

    # Semantic retrieval configuration
    RETRIEVAL_SIMILARITY_THRESHOLD: float = 0.59

    # TiDB database configuration
    TIDB_HOST: str = ""
    TIDB_PORT: int = 4000
    TIDB_USER: str = ""
    TIDB_PASSWORD: str = ""
    TIDB_DATABASE: str = "docusage"

    # Database debugging
    DB_ECHO: bool = False
    
    # Clerk authentication configuration
    CLERK_SECRET_KEY: str = ""
    CLERK_JWT_KEY: str = ""
    CLERK_AUTHORIZED_PARTIES: list[str] = [
        "http://localhost:5173"
    ]

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

# Create the settings object
settings = Settings()