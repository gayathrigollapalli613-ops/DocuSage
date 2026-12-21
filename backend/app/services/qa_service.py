from sqlalchemy.orm import Session

from app.services.retrieval_service import retrieve_relevant_chunks
from app.services.gemini_service import gemini_service


def answer_document_question(
    db: Session,
    document_id: int,
    owner_id: str,
    question: str,
    top_k: int = 3
) -> dict:
    """
    Generate an answer using relevant chunks
    from the user's uploaded document.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant document chunks
    relevant_chunks = retrieve_relevant_chunks(
        db=db,
        document_id=document_id,
        owner_id=owner_id,
        question=question,
        top_k=top_k
    )

    # Step 2: Handle cases where no relevant chunks exist
    if not relevant_chunks:
        return {
            "answer": "I couldn't find relevant information in this document to answer your question.",
            "sources": []
        }

    # Step 3: Prepare document context
    context = "\n\n".join(
        f"[Chunk {chunk.chunk_index}]\n{chunk.content}"
        for chunk in relevant_chunks
    )

    # Step 4: Prepare the Gemini prompt
    prompt = f"""
You are DocuSage, an AI-powered document research assistant.

Answer the user's question using ONLY the information
provided in the document context below.

Instructions:
1. Do not invent information.
2. Do not use outside knowledge.
3. If the context does not contain the answer, clearly say so.
4. Give a clear and simple explanation.
5. Mention the supporting chunk numbers when appropriate.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # Step 5: Generate the answer using Gemini
    answer = gemini_service.generate_response(prompt)

    # Step 6: Return answer and source information
    return {
        "answer": answer,
        "sources": [
            {
                "chunk_index": chunk.chunk_index,
                "content": chunk.content
            }
            for chunk in relevant_chunks
        ]
    }