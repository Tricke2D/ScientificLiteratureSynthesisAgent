from sqlalchemy import text
from sqlalchemy.engine import Engine
from contradiction_detection_service.domain.comparison_result import ComparisonResult

class ContradictionRepository:
    def __init__(self, engine: Engine):
        self._engine = engine

    def save_many(self, comparison_results: list[ComparisonResult]) -> int:
        genuine_contradictions = [r for r in comparison_results if r.is_genuine_contradiction]

        query = text("""
            INSERT INTO contradictions (finding_a_id, finding_b_id, contradiction_type, possible_explanation)
            VALUES (:finding_a_id, :finding_b_id, :contradiction_type, :possible_explanation)
        """)
        with self._engine.begin() as conn:
            for result in genuine_contradictions:
                conn.execute(query, {
                    "finding_a_id": result.finding_a_id,
                    "finding_b_id": result.finding_b_id,
                    "contradiction_type": result.contradiction_type,
                    "possible_explanation": result.possible_explanation,
                })

        return len(genuine_contradictions)
