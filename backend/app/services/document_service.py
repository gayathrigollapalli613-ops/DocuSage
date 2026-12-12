from io import BytesIO
from pathlib import Path

from docx import Document
from pypdf import PdfReader


def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from a PDF document."""

    pdf_reader = PdfReader(BytesIO(file_content))

    extracted_pages = []

    for page in pdf_reader.pages:
        page_text = page.extract_text() or ""

        if page_text.strip():
            extracted_pages.append(page_text)

    return "\n".join(extracted_pages).strip()


def extract_text_from_docx(file_content: bytes) -> str:
    """Extract text from a DOCX document."""

    document = Document(BytesIO(file_content))

    extracted_content = []

    # Extract paragraphs
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_content.append(paragraph.text)

    # Extract table contents
    for table in document.tables:
        for row in table.rows:
            row_content = [
                cell.text.strip()
                for cell in row.cells
                if cell.text.strip()
            ]

            if row_content:
                extracted_content.append(" | ".join(row_content))

    return "\n".join(extracted_content).strip()


def extract_text_from_txt(file_content: bytes) -> str:
    """Extract text from a TXT document."""

    return file_content.decode("utf-8-sig").strip()


def extract_text(filename: str, file_content: bytes) -> str:
    """Identify the file type and extract its text."""

    file_extension = Path(filename).suffix.lower()

    if file_extension == ".pdf":
        return extract_text_from_pdf(file_content)

    elif file_extension == ".docx":
        return extract_text_from_docx(file_content)

    elif file_extension == ".txt":
        return extract_text_from_txt(file_content)

    else:
        raise ValueError(
            f"Unsupported file type: {file_extension}"
        )