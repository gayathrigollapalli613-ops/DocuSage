from pathlib import Path
from tempfile import TemporaryDirectory

from docx import Document
from reportlab.pdfgen import canvas

from app.services.document_service import extract_text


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

    # 4. Test PDF extraction
    pdf_text = extract_text("sample.pdf", pdf_path.read_bytes())

    print("\nPDF extracted text:")
    print(pdf_text)

    assert "DocuSage PDF extraction test." in pdf_text

    # 5. Test DOCX extraction
    docx_text = extract_text("sample.docx", docx_path.read_bytes())

    print("\nDOCX extracted text:")
    print(docx_text)

    assert "DocuSage DOCX extraction test." in docx_text
    assert "Project | DocuSage" in docx_text

    # 6. Test TXT extraction
    txt_text = extract_text("sample.txt", txt_path.read_bytes())

    print("\nTXT extracted text:")
    print(txt_text)

    assert txt_text == "DocuSage TXT extraction test."

    # 7. Test unsupported file type
    try:
        extract_text("sample.png", b"sample content")

    except ValueError as error:
        print("\nUnsupported file test:")
        print(error)

    else:
        raise AssertionError("Unsupported file type was not rejected!")

print("\nAll document extraction tests passed!")