import io

import docx
import PyPDF2


def extract_resume_text(file):
    """Read text from an uploaded PDF, DOCX or TXT resume."""
    name = (file.filename or "").lower()
    data = file.read()
    if name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(io.BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        document = docx.Document(io.BytesIO(data))
        return "\n".join(p.text for p in document.paragraphs)
    if name.endswith(".txt"):
        return data.decode("utf-8", errors="ignore")
    raise ValueError("Unsupported file type")
