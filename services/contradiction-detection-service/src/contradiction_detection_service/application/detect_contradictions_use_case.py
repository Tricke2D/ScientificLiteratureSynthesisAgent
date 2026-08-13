from sqlalchemy import text
from sqlalchemy.engine import Engine
from contradiction_detection_service.application.compare_cluster_findings_use_case import CompareClusterFindingsUseCase
from contradiction_detection_service.infrastructure.contradiction_repository import ContradictionRepository


def _fetch_findings_lookup(engine: Engine) -> dict[int, dict]:
    query = text("""
        SELECT id, claim_text, methodology_summary, sample_size, region, limitation_text
        FROM extracted_findings
    """)
    with engine.connect() as conn:
        rows = conn.execute(query).fetchall()

    return {
        row[0]: {
            "claim_text": row[1],
            "methodology_summary": row[2],
            "sample_size": row[3],
            "region": row[4],
            "limitation_text": row[5],
        }
        for row in rows
    }


def _fetch_clusters(engine: Engine) -> list[tuple[int, str, list[int]]]:
    query = text("SELECT id, topic_label, finding_ids FROM finding_clusters")
    with engine.connect() as conn:
        return conn.execute(query).fetchall()


class DetectContradictionsUseCase:
    def __init__(self, engine: Engine, repository: ContradictionRepository):
        self._engine = engine
        self._repository = repository

    def execute(self) -> None:
        findings_lookup = _fetch_findings_lookup(self._engine)
        clusters = _fetch_clusters(self._engine)

        comparator = CompareClusterFindingsUseCase(findings_lookup)
        total_contradictions = 0

        for cluster_id, topic_label, finding_ids in clusters:
            if len(finding_ids) < 2:
                continue

            print(f"Cluster '{topic_label}' (id={cluster_id}, {len(finding_ids)} finding)")
            results = comparator.execute(finding_ids)
            saved_count = self._repository.save_many(results)
            total_contradictions += saved_count
            print(f"  -> {saved_count} kontradiksi genuine ditemukan & disimpan")

        print(f"\nTotal kontradiksi genuine di seluruh cluster: {total_contradictions}")
