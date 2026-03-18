import tempfile
import unittest
from pathlib import Path

from paper_writer_agent.core.orchestrator import Orchestrator


class TestOrchestratorFlow(unittest.TestCase):
    def test_end_to_end_txt_flow(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            settings_path = tmp_path / "settings.yaml"
            settings_lines = [
                "project:",
                f"  storage_root: {(tmp_path / 'runtime').as_posix()}",
                "ingest:",
                "  allowed_extensions: ['txt']",
                "  chunk_size: 200",
                "  chunk_overlap: 20",
                "retrieval:",
                "  backend: inmemory",
                "  top_k: 3",
                "writer:",
                "  min_evidence_per_paragraph: 1",
                "  max_evidence_per_paragraph: 2",
                "  default_paragraphs_per_section: 1",
                "citation:",
                "  style: IEEE",
            ]
            settings_path.write_text("\n".join(settings_lines), encoding="utf-8")

            doc1 = tmp_path / "paper1.txt"
            doc1.write_text(
                "Retrieval-Augmented Generation improves factual grounding in writing. "
                "The method combines retrieval and generation stages.",
                encoding="utf-8",
            )
            doc2 = tmp_path / "paper2.txt"
            doc2.write_text(
                "Academic writing systems benefit from evidence-linked paragraph generation. "
                "Citation traceability supports reliability.",
                encoding="utf-8",
            )

            orchestrator = Orchestrator(settings_path=str(settings_path))
            project_id = orchestrator.create_project()
            report = orchestrator.ingest([str(doc1), str(doc2)], project_id=project_id)
            self.assertEqual(report.total_sources, 2)

            outline = orchestrator.build_outline("Evidence-aware academic writing", project_id=project_id)
            self.assertTrue(outline.sections)

            drafts = orchestrator.draft_section(outline.sections[0].section_id, project_id=project_id)
            self.assertTrue(drafts)
            paragraph = drafts[0]
            self.assertNotIn("INSUFFICIENT_EVIDENCE", paragraph.paragraph_text)
            self.assertTrue(paragraph.citation_markers)

            artifacts = orchestrator.export_project(project_id=project_id)
            self.assertTrue(Path(artifacts.manuscript_path).exists())
            self.assertTrue(Path(artifacts.bibtex_path).exists())
            self.assertIn("References", Path(artifacts.manuscript_path).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
