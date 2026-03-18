from __future__ import annotations

from pathlib import Path

from paper_writer_agent.core.state import ExportArtifacts, ProjectState


def export_project_markdown(project: ProjectState, output_dir: str) -> ExportArtifacts:
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    manuscript_path = target_dir / "manuscript.md"
    bibtex_path = target_dir / "references.bib"

    lines: list[str] = [f"# {project.outline.title if project.outline else 'Untitled Paper'}", ""]
    if project.outline:
        lines.extend(["## Research Question", "", project.outline.research_question, ""])
        for section in project.outline.sections:
            lines.append(f"## {section.heading}")
            lines.append("")
            section_paragraphs = project.section_drafts.get(section.section_id, [])
            if not section_paragraphs:
                lines.append("_No drafted content._")
                lines.append("")
                continue
            for paragraph in section_paragraphs:
                lines.append(paragraph.paragraph_text)
                lines.append("")

    lines.extend(["## References", ""])
    for citation_key, idx in project.citation_formatter.ordered_keys():
        entry = project.bib_builder.get_entry(citation_key)
        if not entry:
            continue
        ref = project.citation_formatter.format_reference(
            {
                "index": idx,
                "authors": entry.authors,
                "title": entry.title,
                "year": entry.year,
            }
        )
        lines.append(ref)
    lines.append("")

    manuscript_path.write_text("\n".join(lines), encoding="utf-8")
    bibtex_path.write_text(project.bib_builder.to_bibtex(), encoding="utf-8")

    return ExportArtifacts(
        project_id=project.project_id,
        manuscript_path=str(manuscript_path.resolve()),
        bibtex_path=str(bibtex_path.resolve()),
    )
