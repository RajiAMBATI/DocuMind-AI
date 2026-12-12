
import unittest

from ingestion.text_processing import (
    clean_text,
    tokenize,
    chunk_text,
    build_chunks
)


class TestTextProcessing(unittest.TestCase):

    # Test 1: Remove unnecessary whitespace
    def test_clean_text(self):

        self.assertEqual(
            clean_text("  AI\n\t helps   us.  "),
            "AI helps us."
        )

    # Test 2: Preserve financial information

    def test_financial_text(self):

        self.assertEqual(
            clean_text(
                "Revenue:  ₹1,000 crore.\nGrowth: 25%."
            ),
            "Revenue: ₹1,000 crore. Growth: 25%."
        )

    # Test 3: Word tokenization

    def test_tokenize(self):

        self.assertEqual(
            tokenize("AI helps us"),
            ["AI", "helps", "us"]
        )

    # Test 4: Overlapping chunks

    def test_overlap(self):

        result = chunk_text(
            "one two three four five six seven",
            4,
            2
        )

        self.assertEqual(result, [
            "one two three four",
            "three four five six",
            "five six seven"
        ])

    # Test 5: Avoid unnecessary final chunks

    def test_no_redundant_tail(self):

        self.assertEqual(
            chunk_text(
                "one two three four", 4, 2
            ),
            ["one two three four"]
        )

    # Test 6: Empty text

    def test_blank_text(self):

        self.assertEqual(
            chunk_text(" \n\t "),
            []
        )

    # Test 7: Invalid chunk settings

    def test_invalid_settings(self):

        for size, overlap in [
            (0, 0),
            (4, 4),
            (4, -1),
            (4, 5)
        ]:

            with self.subTest(
                size=size,
                overlap=overlap
            ):

                with self.assertRaises(ValueError):

                    chunk_text(
                        "hello",
                        size,
                        overlap
                    )

    # Test 8: Preserve source metadata

    def test_metadata(self):

        pages = [
            {
                "page": 1,
                "text": "one two three"
            },
            {
                "page": 2,
                "text": ""
            },
            {
                "page": 3,
                "text": "four five"
            }
        ]

        result = build_chunks(
            pages,
            "sample.pdf",
            3,
            1
        )

        self.assertEqual(
            [r["page"] for r in result],
            [1, 3]
        )

        self.assertEqual(result[0], {
            "chunk_id": "p0001-c0001",
            "source_file": "sample.pdf",
            "page": 1,
            "word_count": 3,
            "text": "one two three"
        })

        self.assertEqual(
            result[1]["text"],
            "four five"
        )


if __name__ == "__main__":
    unittest.main()
