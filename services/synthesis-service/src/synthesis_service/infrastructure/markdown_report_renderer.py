from pathlib import Path


def render_topic_section(
    topic: str, consensus_text: str, contradiction_text: str,
    gap_text: str, references: list[dict], papers_lookup: dict[int, dict],
) -> str:
    if references:
        reference_lines = [
            f"[{ref['footnote_number']}] {papers_lookup[ref['paper_id']].get('authors', 'Unknown')} "
            f"({papers_lookup[ref['paper_id']].get('year', 'n.d.')}). *{papers_lookup[ref['paper_id']].get('title', 'Untitled')}*."
            for ref in references
        ]
        references_text = "\\n".join(reference_lines)
    else:
        references_text = "_Tidak ada referensi bernomor untuk bagian ini._"

    return f"""## {topic}

### Konsensus
{consensus_text}

### Kontradiksi
{contradiction_text}

### Gap Riset
{gap_text}

### Referensi
{references_text}
"""


def render_full_report(topic_sections: list[str], report_title: str = "Literature Synthesis Report") -> str:
    header = f"# {report_title}\\n\\n_Digenerate otomatis oleh Scientific Literature Synthesis Agent._\\n\\n---\\n\\n"
    return header + "\\n---\\n\\n".join(topic_sections)


def write_report_to_file(report_content: str, output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(report_content, encoding="utf-8")
