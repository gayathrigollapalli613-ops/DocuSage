
from google import genai
from google.genai import types

from app.core.config import settings

class EmbeddingGenerationError(Exception):
    """Raised when Gemini embedding generation fails."""
    pass

class EmbeddingService:

    MODEL_NAME = "gemini-embedding-001"
    OUTPUT_DIMENSIONS = 768

    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError(
                "Gemini API key is not configured."
            )

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def generate_embedding(
        self,
        text: str,
        task_type: str = "RETRIEVAL_DOCUMENT"
    ) -> list[float]:

        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        try:
            response = self.client.models.embed_content(
                model=self.MODEL_NAME,
                contents=text,
                config=types.EmbedContentConfig(
                    task_type=task_type,
                    output_dimensionality=self.OUTPUT_DIMENSIONS
                )
            )

            if not response.embeddings:
                raise EmbeddingGenerationError(
                    "Gemini returned no embedding."
                )

            values = response.embeddings[0].values

            if not values or len(values) != self.OUTPUT_DIMENSIONS:
                raise EmbeddingGenerationError(
                    "Gemini returned an invalid embedding."
                )

            return values

        except EmbeddingGenerationError:
            raise

        except Exception as error:
            raise EmbeddingGenerationError(
                "Failed to generate document embedding."
            ) from error
embedding_service = EmbeddingService()
