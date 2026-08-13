import re

CITATION_MARKER_PATTERN = re.compile(r"\[\[F(\d+(?:,F\d+)*)\]\]")


def _extract_finding_ids_from_marker(marker_content: str) -> list[int]:
    parts = marker_content.replace("F", "").split(",")
    return [int(p) for p in parts if p.isdigit()]


def replace_markers_with_footnotes(
    text_with_markers: str, finding_to_paper: dict[int, dict]
) -> tuple[str, list[dict]]:
    footnote_order: list[int] = []
    footnote_number_by_paper: dict[int, int] = {}

    def _replace(match: re.Match) -> str:
        finding_ids = _extract_finding_ids_from_marker(match.group(1))
        footnote_numbers = []
        for finding_id in finding_ids:
            paper = finding_to_paper.get(finding_id)
            if not paper:
                continue
            paper_id = paper["paper_id"]
            if paper_id not in footnote_number_by_paper:
                footnote_order.append(paper_id)
                footnote_number_by_paper[paper_id] = len(footnote_order)
            footnote_numbers.append(footnote_number_by_paper[paper_id])

        unique_sorted_numbers = sorted(set(footnote_numbers))
        return "".join(f"[{n}]" for n in unique_sorted_numbers)

    annotated_text = CITATION_MARKER_PATTERN.sub(_replace, text_with_markers)

    references = [
        {"footnote_number": footnote_number_by_paper[paper_id], "paper_id": paper_id}
        for paper_id in footnote_order
    ]
    return annotated_text, references
