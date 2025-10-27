import PyPDF2

def extract_text_by_page(pdf_path: str) -> list[dict]:
    """Return list of dicts: { 'page_num': int, 'text': str }."""
    pages = []
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for i, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            pages.append({"page_num": i, "text": text})
    return pages
