from pathlib import Path
from tempfile import TemporaryDirectory

from docx import Document
from reportlab.pdfgen import canvas

from app.services.document_service import (
    extract_text,
    EmptyDocumentError,
    InvalidDocumentError,
    UnsupportedDocumentTypeError
)


def expect_error(filename, content, expected_error):
    """Verify that extraction raises the expected exception."""

    try:
        extract_text(filename, content)

    except expected_error as error:
        print(f"Passed: {filename} -> {error}")

    else:
        raise AssertionError(
            f"Expected {expected_error.__name__} for {filename}"
        )


with TemporaryDirectory() as temp_dir:

    temp_path = Path(temp_dir)

    # 1. Create a sample PDF
    pdf_path = temp_path / "sample.pdf"

    pdf = canvas.Canvas(str(pdf_path))
    pdf.drawString(72, 750, "DocuSage PDF extraction test.")
    pdf.save()

    # 2. Create a sample DOCX
    docx_path = temp_path / "sample.docx"

    document = Document()
    document.add_paragraph("DocuSage DOCX extraction test.")

    table = document.add_table(rows=1, cols=2)
    table.cell(0, 0).text = "Project"
    table.cell(0, 1).text = "DocuSage"

    document.save(docx_path)

    # 3. Create a sample TXT
    txt_path = temp_path / "sample.txt"

    txt_path.write_text(
        "DocuSage TXT extraction test.",
        encoding="utf-8"
    )

    # 4. Test successful PDF extraction
    pdf_text = extract_text("sample.pdf", pdf_path.read_bytes())
    assert "DocuSage PDF extraction test." in pdf_text
    print("Passed: PDF extraction")

    # 5. Test successful DOCX extraction
    docx_text = extract_text("sample.docx", docx_path.read_bytes())

    assert "DocuSage DOCX extraction test." in docx_text
    assert "Project | DocuSage" in docx_text
    print("Passed: DOCX paragraph and table extraction")

    # 6. Test successful TXT extraction
    txt_text = extract_text("sample.txt", txt_path.read_bytes())

    assert txt_text == "DocuSage TXT extraction test."
    print("Passed: TXT extraction")

    # 7. Test empty document
    expect_error(
        "empty.txt",
        b"",
        EmptyDocumentError
    )

    # 8. Test unsupported file type
    expect_error(
        "sample.png",
        b"sample content",
        UnsupportedDocumentTypeError
    )

    # 9. Test invalid PDF
    expect_error(
        "broken.pdf",
        b"This is not a valid PDF document.",
        InvalidDocumentError
    )

    # 10. Test invalid DOCX
    expect_error(
        "broken.docx",
        b"This is not a valid DOCX document.",
        InvalidDocumentError
    )

    # 11. Test invalid UTF-8 text
    expect_error(
        "invalid.txt",
        b"\xff\xfe\xfa",
        InvalidDocumentError
    )

    # 12. Test a valid file containing only whitespace
    blank_text = extract_text("blank.txt", b"   \n  ")

    assert blank_text == ""
    print("Passed: Blank text document handled correctly")


print("\nAll document processing tests passed!")