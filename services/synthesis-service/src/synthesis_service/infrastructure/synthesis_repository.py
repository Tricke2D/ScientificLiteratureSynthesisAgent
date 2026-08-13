from sqlalchemy import text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError

class SynthesisRepository:
    def __init__(self, engine: Engine):
        self._engine = engine

    def upsert_consensus_and_gap(self, topic: str, consensus_summary: str, gap_identified: str) -> int:
        try:
            with self._engine.begin() as conn:
                existing = conn.execute(
                    text("SELECT id FROM synthesis_report WHERE topic = :topic"), {"topic": topic}
                ).fetchone()

                if existing:
                    conn.execute(text("""
                        UPDATE synthesis_report
                        SET consensus_summary = :consensus_summary, gap_identified = :gap_identified
                        WHERE id = :id
                    """), {"consensus_summary": consensus_summary, "gap_identified": gap_identified, "id": existing[0]})
                    return existing[0]

                result = conn.execute(text("""
                    INSERT INTO synthesis_report (topic, consensus_summary, gap_identified)
                    VALUES (:topic, :consensus_summary, :gap_identified)
                    RETURNING id
                """), {"topic": topic, "consensus_summary": consensus_summary, "gap_identified": gap_identified})
                return result.fetchone()[0]
        except SQLAlchemyError as e:
            print(f"[ERROR] Database error: {e}")
            raise

    def update_contradiction_summary(self, topic: str, contradiction_summary: str) -> None:
        try:
            with self._engine.begin() as conn:
                conn.execute(
                    text("UPDATE synthesis_report SET contradiction_summary = :cs WHERE topic = :topic"),
                    {"cs": contradiction_summary, "topic": topic}
                )
        except SQLAlchemyError as e:
            print(f"[ERROR] Database error: {e}")
            raise