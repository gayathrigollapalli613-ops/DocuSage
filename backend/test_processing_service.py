from io import BytesIO

from docx import Document
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph

from app.services.processing_service import process_document


# Common sample text (long enough to create multiple chunks)
sample_text = (
    "DocuSage pipeline integration test. "
    "This document verifies text extraction and chunk creation. "
) * 40


# --------------------------------------------------
# 1. Create a sample PDF in memory
# --------------------------------------------------

pdf_buffer = BytesIO()

pdf_document = SimpleDocTemplate(pdf_buffer)

styles = getSampleStyleSheet()

pdf_content = [
    Paragraph(sample_text, styles["BodyText"])
]

pdf_document.build(pdf_content)

pdf_bytes = pdf_buffer.getvalue()


# --------------------------------------------------
# 2. Create a sample DOCX in memory
# --------------------------------------------------

docx_buffer = BytesIO()

word_document = Document()

word_document.add_paragraph(sample_text)

word_document.save(docx_buffer)

docx_bytes = docx_buffer.getvalue()


# --------------------------------------------------
# 3. Prepare sample TXT content
# --------------------------------------------------

txt_bytes = sample_text.encode("utf-8")


# --------------------------------------------------
# 4. Define a reusable pipeline test
# --------------------------------------------------

def test_processing_pipeline(filename, file_content):

    result = process_document(
        filename,
        file_content,
        chunk_size=1000,
        overlap=150
    )

    # Verify the returned filename
    assert result["filename"] == filename

    # Verify extracted text
    assert "DocuSage pipeline integration test." in (
        result["extracted_text"]
    )

    # Verify character count
    assert result["character_count"] == len(
        result["extracted_text"]
    )

    # Verify multiple chunks were generated
    assert result["chunk_count"] > 1

    # Verify chunk count matches the chunk list
    assert result["chunk_count"] == len(result["chunks"])

    # Verify chunk indexes
    for index, chunk in enumerate(result["chunks"]):
        assert chunk["chunk_index"] == index
        assert chunk["text"].strip()

    print(f"Passed: {filename}")
    print(f"Extracted characters: {result['character_count']}")
    print(f"Generated chunks: {result['chunk_count']}")


# --------------------------------------------------
# 5. Test all three document formats
# --------------------------------------------------

test_processing_pipeline("sample.pdf", pdf_bytes)

test_processing_pipeline("sample.docx", docx_bytes)

test_processing_pipeline("sample.txt", txt_bytes)


print("\nAll document processing pipeline tests passed!")