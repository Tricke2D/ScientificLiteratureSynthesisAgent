import fitz
import pdfplumber

MIN_ACCEPTABLE_TEXT_LENGTH = 500

def extract_text_with_pymupdf(pdf_path: str) -> str:
    text_parts = []
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text_parts.append(page.get_text())
    return "\n".join(text_parts)

def extract_text_with_pdfplumber(pdf_path: str) -> str:
    text_parts = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text_parts.append(page_text)
    return "\n".join(text_parts)

def extract_pdf_text(pdf_path: str) -> str:
    primary_text = extract_text_with_pymupdf(pdf_path)
    if len(primary_text.strip()) >= MIN_ACCEPTABLE_TEXT_LENGTH:
        return primary_text

    fallback_text = extract_text_with_pdfplumber(pdf_path)
    return fallback_text if len(fallback_text.strip()) > len(primary_text.strip()) else primary_text