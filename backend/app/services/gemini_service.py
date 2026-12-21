from google import genai

from app.core.config import settings


class GeminiService:

    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("Gemini API key is not configured.")

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def generate_response(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text


gemini_service = GeminiService()