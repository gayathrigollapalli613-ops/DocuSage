
from app.services.embedding_service import embedding_service


sample_text = """
DocuSage is an AI-powered research and knowledge assistant.
It helps users upload documents and find useful information.
"""

embedding = embedding_service.generate_embedding(
    text=sample_text,
    task_type="RETRIEVAL_DOCUMENT"
)

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 5 values:", embedding[:5])
