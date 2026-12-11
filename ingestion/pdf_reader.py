
from pypdf import PdfReader


def extract_pages(pdf_file):

    reader = PdfReader(pdf_file)

    if reader.is_encrypted:
        raise ValueError("Password-protected PDF.")

    pages = []

    for page_number, page in enumerate(
        reader.pages, start=1
    ):

        text = (page.extract_text() or "").strip()

        pages.append({
            "page": page_number,
            "text": text
        })

    return pages


def get_statistics(pages):

    total_pages = len(pages)

    total_words = sum(
        len(page["text"].split())
        for page in pages
    )

    total_characters = sum(
        len(page["text"])
        for page in pages
    )

    return {
        "pages": total_pages,
        "words": total_words,
        "characters": total_characters
    }
