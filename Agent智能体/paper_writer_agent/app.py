from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

import streamlit as st

# Make package imports work when launching from different working directories.
if __package__ is None or __package__ == "":
    import sys

    project_root = Path(__file__).resolve().parents[1]
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))

from paper_writer_agent.core.orchestrator import Orchestrator


def _init_session() -> None:
    if "orchestrator" not in st.session_state:
        st.session_state["orchestrator"] = Orchestrator()
    if "project_id" not in st.session_state:
        orchestrator: Orchestrator = st.session_state["orchestrator"]
        st.session_state["project_id"] = orchestrator.create_project(name="default_paper_project")


def _project_page(orchestrator: Orchestrator, project_id: str) -> None:
    st.subheader("Project Workspace")
    project = orchestrator.get_project(project_id)
    llm_status = orchestrator.llm_status()
    st.write(f"Project ID: `{project.project_id}`")
    st.write(f"Storage: `{project.root_dir}`")
    st.write(f"Sources: `{len(project.sources)}` | Chunks: `{len(project.chunks)}`")
    st.write(
        "LLM: "
        f"`{llm_status.provider}:{llm_status.model_name}` | "
        f"available=`{llm_status.available}` | "
        f"reason=`{llm_status.reason or 'ok'}`"
    )

    uploaded = st.file_uploader(
        "Upload local sources (TXT/PDF)",
        type=["txt", "pdf"],
        accept_multiple_files=True,
    )
    if st.button("Ingest Documents", type="primary"):
        if not uploaded:
            st.warning("Please upload at least one file.")
            return

        upload_dir = Path(project.root_dir) / "uploads"
        upload_dir.mkdir(parents=True, exist_ok=True)
        saved_paths: list[str] = []
        for file in uploaded:
            save_path = upload_dir / file.name
            save_path.write_bytes(file.getbuffer())
            saved_paths.append(str(save_path))

        report = orchestrator.ingest(saved_paths, project_id=project_id)
        st.success("Ingestion complete.")
        st.json(asdict(report))


def _outline_page(orchestrator: Orchestrator, project_id: str) -> None:
    st.subheader("Outline Planning")
    topic = st.text_input("Research topic", value="Efficient retrieval-augmented generation for academic writing")
    para_count = st.number_input("Paragraphs per section", min_value=1, max_value=8, value=2)

    if st.button("Build Outline", type="primary"):
        outline = orchestrator.build_outline(
            topic=topic,
            project_id=project_id,
            constraints={"paragraphs_per_section": int(para_count)},
        )
        st.success("Outline generated.")
        st.write(f"Title: **{outline.title}**")
        st.write(f"Research Question: {outline.research_question}")
        for section in outline.sections:
            st.markdown(f"- `{section.section_id}`: {section.heading} ({section.target_paragraphs} paragraphs)")

    project = orchestrator.get_project(project_id)
    if project.outline:
        st.markdown("### Current Outline")
        for section in project.outline.sections:
            st.write(f"{section.heading}: {section.objective}")


def _writing_page(orchestrator: Orchestrator, project_id: str) -> None:
    st.subheader("Section Drafting")
    project = orchestrator.get_project(project_id)
    if not project.outline:
        st.info("Build an outline first.")
        return

    section_ids = [section.section_id for section in project.outline.sections]
    selected_section = st.selectbox("Section", options=section_ids)

    if st.button("Draft Selected Section", type="primary"):
        paragraphs = orchestrator.draft_section(selected_section, project_id=project_id)
        st.success(f"Generated {len(paragraphs)} paragraphs.")

    if selected_section in project.section_drafts:
        st.markdown("### Draft Output")
        for idx, paragraph in enumerate(project.section_drafts[selected_section], start=1):
            st.markdown(f"**Paragraph {idx}**")
            st.write(paragraph.paragraph_text)
            with st.expander("Evidence"):
                if not paragraph.evidence_list:
                    st.write("No evidence bound.")
                for ev in paragraph.evidence_list:
                    st.write(
                        {
                            "chunk_id": ev.chunk_id,
                            "citation_key": ev.source_citation_key,
                            "confidence": ev.confidence,
                            "reason": ev.reason,
                            "quote": ev.quote,
                        }
                    )

            revise_key = f"revise_{selected_section}_{idx}"
            if st.button("Conservative Rewrite", key=revise_key):
                revised = orchestrator.revise_text(paragraph.paragraph_text, mode="conservative")
                paragraph.paragraph_text = revised.revised_text
                st.success("Paragraph rewritten conservatively.")
                st.write(revised.revised_text)


def _export_page(orchestrator: Orchestrator, project_id: str) -> None:
    st.subheader("Export")
    project = orchestrator.get_project(project_id)
    if not project.section_drafts:
        st.info("Draft at least one section before export.")
        return

    if st.button("Export Manuscript + BibTeX", type="primary"):
        artifacts = orchestrator.export_project(project_id)
        st.success("Export complete.")
        st.write(f"Manuscript: `{artifacts.manuscript_path}`")
        st.write(f"BibTeX: `{artifacts.bibtex_path}`")
        st.markdown("Preview available in generated files.")


def main() -> None:
    st.set_page_config(page_title="Paper Writer Agent", layout="wide")
    _init_session()
    orchestrator: Orchestrator = st.session_state["orchestrator"]
    project_id: str = st.session_state["project_id"]

    st.title("Paper Writer Agent")
    st.caption("Local-first academic writing assistant with evidence binding and IEEE citations.")

    with st.sidebar:
        st.markdown("### Navigation")
        page = st.radio("Go to", ["Project", "Outline", "Writing", "Export"])
        llm_status = orchestrator.llm_status()
        st.caption(
            f"LLM: {llm_status.provider}/{llm_status.model_name} | "
            f"available={llm_status.available}"
        )
        if st.button("Create New Project"):
            st.session_state["project_id"] = orchestrator.create_project()
            st.rerun()
        st.write(f"Active Project: `{st.session_state['project_id']}`")

    if page == "Project":
        _project_page(orchestrator, project_id)
    elif page == "Outline":
        _outline_page(orchestrator, project_id)
    elif page == "Writing":
        _writing_page(orchestrator, project_id)
    elif page == "Export":
        _export_page(orchestrator, project_id)


if __name__ == "__main__":
    main()
