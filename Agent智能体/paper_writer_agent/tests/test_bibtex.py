import unittest

from paper_writer_agent.citation.bibtex import BibEntry, BibTeXBuilder


class TestBibTeXBuilder(unittest.TestCase):
    def test_deduplicate_same_entry(self):
        builder = BibTeXBuilder()
        key1 = builder.add_entry(
            BibEntry(
                key="",
                title="A Study on RAG",
                authors=["Alice Smith"],
                year="2024",
            )
        )
        key2 = builder.add_entry(
            BibEntry(
                key="",
                title="A Study on RAG",
                authors=["Alice Smith"],
                year="2024",
            )
        )
        self.assertEqual(key1, key2)

    def test_bibtex_output_contains_misc(self):
        builder = BibTeXBuilder()
        key = builder.add_entry(
            BibEntry(
                key="rag2024",
                title="A Study on RAG",
                authors=["Alice Smith"],
                year="2024",
            )
        )
        text = builder.to_bibtex()
        self.assertIn("@misc", text)
        self.assertIn(key, text)


if __name__ == "__main__":
    unittest.main()
