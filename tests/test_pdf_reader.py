
import unittest
from io import BytesIO

from pypdf import PdfWriter

from ingestion.pdf_reader import (
    extract_pages,
    get_statistics
)


class TestPDFReader(unittest.TestCase):

    # Test 1: Document statistics
    def test_statistics(self):

        pages = [
            {"page": 1, "text": "Hello World"},
            {"page": 2, "text": "DocuMind AI"}
        ]

        result = get_statistics(pages)

        self.assertEqual(result["pages"], 2)
        self.assertEqual(result["words"], 4)
        self.assertEqual(result["characters"], 22)

    # Test 2: Empty document

    def test_empty_document(self):

        result = get_statistics([])

        self.assertEqual(result["pages"], 0)
        self.assertEqual(result["words"], 0)
        self.assertEqual(result["characters"], 0)

    # Test 3: Blank PDF

    def test_blank_pdf(self):

        writer = PdfWriter()

        writer.add_blank_page(
            width=100,
            height=100
        )

        pdf_file = BytesIO()

        writer.write(pdf_file)
        pdf_file.seek(0)

        pages = extract_pages(pdf_file)

        self.assertEqual(len(pages), 1)
        self.assertEqual(pages[0]["page"], 1)
        self.assertEqual(pages[0]["text"], "")

    # Test 4: Multiple pages

    def test_multiple_pages(self):

        writer = PdfWriter()

        for i in range(3):
            writer.add_blank_page(
                width=100,
                height=100
            )

        pdf_file = BytesIO()

        writer.write(pdf_file)
        pdf_file.seek(0)

        pages = extract_pages(pdf_file)

        self.assertEqual(len(pages), 3)

        self.assertEqual(
            [page["page"] for page in pages],
            [1, 2, 3]
        )

    # Test 5: Password-protected PDF

    def test_encrypted_pdf(self):

        writer = PdfWriter()

        writer.add_blank_page(
            width=100,
            height=100
        )

        writer.encrypt("testpassword")

        pdf_file = BytesIO()

        writer.write(pdf_file)
        pdf_file.seek(0)

        with self.assertRaises(ValueError):
            extract_pages(pdf_file)


if __name__ == "__main__":
    unittest.main()
