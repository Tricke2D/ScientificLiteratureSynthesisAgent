from sqlalchemy import text
from sqlalchemy.engine import Engine


class FindingVectorRepository:
    def __init__(self, engine: Engine):
        self._engine = engine

    def fetch_findings_without_embedding(self) -> list[tuple[int, str]]:
        query = text("SELECT id, claim_text FROM extracted_findings WHERE embedding IS NULL")
        with self._engine.connect() as conn:
            return conn.execute(query).fetchall()

    def update_embedding(self, finding_id: int, embedding: list[float]) -> None:
        embedding_literal = "[" + ",".join(str(v) for v in embedding) + "]"
        query = text("UPDATE extracted_findings SET embedding = :embedding WHERE id = :id")
        with self._engine.begin() as conn:
            conn.execute(query, {"embedding": embedding_literal, "id": finding_id})

    def find_similar_findings(self, reference_embedding: list[float], top_k: int = 5):
        embedding_literal = "[" + ",".join(str(v) for v in reference_embedding) + "]"
        query = text("""
            SELECT id, claim_text, embedding <=> CAST(:embedding AS vector) AS distance
            FROM extracted_findings
            WHERE embedding IS NOT NULL
            ORDER BY distance ASC
            LIMIT :top_k
        """)
        with self._engine.connect() as conn:
            return conn.execute(query, {"embedding": embedding_literal, "top_k": top_k}).fetchall()
