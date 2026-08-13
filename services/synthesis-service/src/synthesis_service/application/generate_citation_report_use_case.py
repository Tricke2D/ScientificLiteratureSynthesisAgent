from sqlalchemy import text
from sqlalchemy.engine import Engine
from synthesis_service.infrastructure.citation_mapper import replace_markers_with_footnotes
from synthesis_service.infrastructure.markdown_report_renderer import (
    render_topic_section, render_full_report, write_report_to_file
)

SECTION_SEPARATOR = "\\n\\n@@CONTRADICTION_SECTION@@\\n\\n"


def _fetch_synthesis_rows(engine: Engine):
    query = text("SELECT topic, consensus_summary, contradiction_summary, gap_identified FROM synthesis_report")
    with engine.connect() as conn:
        return conn.execute(query).fetchall()


def _fetch_finding_to_paper(engine: Engine) -> dict[int, dict]:
    query = text("""
        SELECT ef.id AS finding_id, p.id AS paper_id
        FROM extracted_findings ef
        JOIN papers p ON p.id = ef.paper_id
    """)
    with engine.connect() as conn:
        rows = conn.execute(query).fetchall()
    return {row[0]: {"paper_id": row[1]} for row in rows}


def _fetch_papers_lookup(engine: Engine) -> dict[int, dict]:
    query = text("SELECT id, title, authors, year FROM papers")
    with engine.connect() as conn:
        rows = conn.execute(query).fetchall()
    return {row[0]: {"title": row[1], "authors": row[2], "year": row[3]} for row in rows}


class GenerateCitationReportUseCase:
    def __init__(self, engine: Engine):
        self._engine = engine

    def execute(self, output_path: str = "output/reports/synthesis_report.md") -> None:
        synthesis_rows = _fetch_synthesis_rows(self._engine)
        finding_to_paper = _fetch_finding_to_paper(self._engine)
        papers_lookup = _fetch_papers_lookup(self._engine)

        topic_sections = []
        for row in synthesis_rows:
            consensus = row[1] or ""
            contradiction = row[2] or ""
            gap = row[3] or "-"

            combined_text = consensus + SECTION_SEPARATOR + contradiction
            annotated_combined, references = replace_markers_with_footnotes(combined_text, finding_to_paper)

            if SECTION_SEPARATOR in annotated_combined:
                consensus_annotated, contradiction_annotated = annotated_combined.split(SECTION_SEPARATOR, 1)
            else:
                consensus_annotated = annotated_combined
                contradiction_annotated = contradiction

            section = render_topic_section(
                topic=row[0],
                consensus_text=consensus_annotated,
                contradiction_text=contradiction_annotated,
                gap_text=gap,
                references=references,
                papers_lookup=papers_lookup,
            )
            topic_sections.append(section)

        full_report = render_full_report(topic_sections)
        write_report_to_file(full_report, output_path)
        print(f"Laporan tersimpan di: {output_path}")
