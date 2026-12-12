from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile

from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from pypdf import PdfReader
from pypdf.errors import PyPdfError


# Custom exceptions for document processing
class DocumentProcessingError(Exception):
    """Base exception for document processing errors."""


class EmptyDocumentError(DocumentProcessingError):
    """Raised when an uploaded document is empty."""


class UnsupportedDocumentTypeError(DocumentProcessingError):
    """Raised when the uploaded file type is unsupported."""


class InvalidDocumentError(DocumentProcessingError):
    """Raised when a document cannot be processed."""


def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from a PDF document."""

    try:
        pdf_reader = PdfReader(BytesIO(file_content))

        if pdf_reader.is_encrypted:
            raise InvalidDocumentError(
                "Password-protected PDFs are not supported yet."
            )

        extracted_pages = []

        for page in pdf_reader.pages:
            page_text = page.extract_text() or ""

            if page_text.strip():
                extracted_pages.append(page_text)

        return "\n".join(extracted_pages).strip()

    except InvalidDocumentError:
        raise

    except (PyPdfError, OSError, ValueError, KeyError) as error:
        raise InvalidDocumentError(
            "The PDF file is invalid or cannot be read."
        ) from error


def extract_text_from_docx(file_content: bytes) -> str:
    """Extract text from a DOCX document."""

    try:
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

    except (
        PackageNotFoundError,
        BadZipFile,
        OSError,
        ValueError,
        KeyError
    ) as error:
        raise InvalidDocumentError(
            "The DOCX file is invalid or cannot be read."
        ) from error


def extract_text_from_txt(file_content: bytes) -> str:
    """Extract text from a TXT document."""

    try:
        return file_content.decode("utf-8-sig").strip()

    except UnicodeDecodeError as error:
        raise InvalidDocumentError(
            "The TXT file must use UTF-8 encoding."
        ) from error


def extract_text(filename: str, file_content: bytes) -> str:
    """Validate the file and extract its text."""

    # Check for empty uploads
    if not file_content:
        raise EmptyDocumentError(
            "The uploaded document is empty."
        )

    # Check the filename and extension
    if not filename:
        raise UnsupportedDocumentTypeError(
            "A filename with a supported extension is required."
        )

    file_extension = Path(filename).suffix.lower()

    if file_extension == ".pdf":
        return extract_text_from_pdf(file_content)

    elif file_extension == ".docx":
        return extract_text_from_docx(file_content)

    elif file_extension == ".txt":
        return extract_text_from_txt(file_content)

    else:
        raise UnsupportedDocumentTypeError(
            f"Unsupported file type: {file_extension or 'no extension'}"
        )