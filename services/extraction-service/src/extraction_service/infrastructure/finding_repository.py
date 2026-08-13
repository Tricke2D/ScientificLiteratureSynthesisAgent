from sqlalchemy import text
from sqlalchemy.engine import Engine
from extraction_service.domain.finding import Finding

class FindingRepository:
    def __init__(self, engine: Engine):
        self._engine = engine

    def save_many(self, findings: list[Finding]) -> None:
        query = text("""
            INSERT INTO extracted_findings
                (paper_id, claim_text, methodology_summary, sample_size, region, limitation_text)
            VALUES
                (:paper_id, :claim_text, :methodology_summary, :sample_size, :region, :limitation_text)
        """)
        with self._engine.begin() as conn:
            for finding in findings:
                conn.execute(query, {
                    "paper_id": finding.paper_id,
                    "claim_text": finding.claim_text,
                    "methodology_summary": finding.methodology_summary,
                    "sample_size": finding.sample_size,
                    "region": finding.region,
                    "limitation_text": finding.limitation_text,
                })
