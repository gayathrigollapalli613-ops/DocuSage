from app.services.document_service import extract_text
from app.services.text_processing_service import chunk_text


def process_document(
    filename: str,
    file_content: bytes,
    chunk_size: int = 1000,
    overlap: int = 150
) -> dict:
    """
    Extract text from a document and divide it into chunks.
    """

    # Step 1: Extract text from the document
    extracted_text = extract_text(
        filename,
        file_content
    )

    # Step 2: Divide the extracted text into chunks
    chunks = chunk_text(
        extracted_text,
        chunk_size=chunk_size,
        overlap=overlap
    )

    # Step 3: Prepare the processing result
    return {
        "filename": filename,
        "extracted_text": extracted_text,
        "character_count": len(extracted_text),
        "chunk_count": len(chunks),
        "chunks": [
            {
                "chunk_index": index,
                "text": chunk
            }
            for index, chunk in enumerate(chunks)
        ]
    }