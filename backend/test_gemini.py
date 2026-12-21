from app.services.gemini_service import gemini_service


response = gemini_service.generate_response(
    "Explain artificial intelligence in three simple sentences."
)

print("Gemini API Response:")
print(response)