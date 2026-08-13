from pathlib import Path
from ingestion_service.domain.paper import Paper
from ingestion_service.infrastructure.pdf_text_extractor import extract_pdf_text
from ingestion_service.infrastructure.paper_metadata_parser import guess_title, guess_year
from ingestion_service.infrastructure.paper_repository import PaperRepository

class IngestPaperUseCase:
    def __init__(self, repository: PaperRepository):
        self._repository = repository

    def execute(self, pdf_path: str) -> Paper:
        raw_text = extract_pdf_text(pdf_path)
        first_page_text = raw_text[:1500]

        paper = Paper(
            title=guess_title(first_page_text),
            filename=Path(pdf_path).name,
            raw_text=raw_text,
            year=guess_year(raw_text),
            authors=None
        )

        paper_id = self._repository.save(paper)
        if paper_id is None:
            print(f"[SKIP] {paper.filename} sudah pernah di-ingest sebelumnya")
        else:
            print(f"[OK] {paper.filename} -> paper_id={paper_id}")

        return paper