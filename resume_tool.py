
from crewai.tools import tool
from pypdf import PdfReader
import os

@tool("Resume Analysis Tool")
def resume(file_path: str) -> str:
    """
    Extract text from the uploaded candidate resume PDF.

    Args:
        file_path: Complete path of the uploaded PDF.

    Returns:
        Extracted resume text.
    """
    try:
        if not os.path.exists(file_path):
            return f"Resume not found: {file_path}"

        reader = PdfReader(file_path)

        resume_text = ""

        for page in reader.pages:
            resume_text += page.extract_text() or ""

        if not resume_text.strip():
            return "No readable text found in PDF. OCR may be required."

        return resume_text

    except Exception as e:
        return f"Resume extraction error: {str(e)}"
