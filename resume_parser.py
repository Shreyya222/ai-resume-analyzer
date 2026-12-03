from io import BytesIO
from docx import Document
from pypdf import PdfReader


def extract_resume_text(uploaded_file) -> str:
    """Extract text from a Streamlit-uploaded PDF, DOCX or TXT file."""
    filename = uploaded_file.name.lower()
    raw = uploaded_file.getvalue()

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(raw))
        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")
        return "\n".join(pages)

    if filename.endswith(".docx"):
        document = Document(BytesIO(raw))
        paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
        # Include text from tables because many resumes use tables for layout.
        for table in document.tables:
            for row in table.rows:
                paragraphs.append(" | ".join(cell.text.strip() for cell in row.cells))
        return "\n".join(paragraphs)

    if filename.endswith(".txt"):
        return raw.decode("utf-8", errors="replace")

    raise ValueError("Unsupported file type. Upload PDF, DOCX or TXT.")
