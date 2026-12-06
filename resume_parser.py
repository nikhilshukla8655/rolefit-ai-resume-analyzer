import re
import pymupdf


def extract_resume_text(pdf_bytes: bytes) -> str:
    """Extracts and lightly cleans text from uploaded PDF bytes."""
    if not pdf_bytes:
        raise ValueError("Uploaded PDF file is empty.")

    text_pages: list[str] = []

    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
        for page_num, page in enumerate(doc, start=1):
            page_text = page.get_text("text")
            if page_text and page_text.strip():
                text_pages.append(f"--- Page {page_num} ---\n{page_text.strip()}")

    combined_text = "\n\n".join(text_pages)
    cleaned_text = re.sub(r"\n{3,}", "\n\n", combined_text).strip()

    if not cleaned_text:
        raise ValueError(
            "No extractable text found in the PDF. It may be a scanned/image-only PDF."
        )

    return cleaned_text