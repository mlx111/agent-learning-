import unittest

from paper_writer_agent.citation.ieee import IEEECitationFormatter


class TestIEEECitationFormatter(unittest.TestCase):
    def test_in_text_numbering_order(self):
        formatter = IEEECitationFormatter()
        markers = formatter.format_in_text(["key_a", "key_b", "key_a"])
        self.assertEqual(markers, "[1] [2]")
        markers_again = formatter.format_in_text(["key_b"])
        self.assertEqual(markers_again, "[2]")

    def test_reference_format(self):
        formatter = IEEECitationFormatter()
        formatted = formatter.format_reference(
            {"index": 3, "authors": ["A. Smith", "B. Lee"], "title": "Test Title", "year": "2025"}
        )
        self.assertIn("[3]", formatted)
        self.assertIn('"Test Title,"', formatted)


if __name__ == "__main__":
    unittest.main()
