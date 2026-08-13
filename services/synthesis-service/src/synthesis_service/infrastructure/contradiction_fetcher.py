from sqlalchemy import text
from sqlalchemy.engine import Engine

def fetch_contradictions_for_cluster(engine: Engine, finding_ids: list[int]) -> list[dict]:
    query = text("""
        SELECT c.finding_a_id, fa.claim_text AS claim_a, fa.sample_size AS sample_size_a,
               c.finding_b_id, fb.claim_text AS claim_b, fb.sample_size AS sample_size_b,
               c.contradiction_type, c.possible_explanation
        FROM contradictions c
        JOIN extracted_findings fa ON fa.id = c.finding_a_id
        JOIN extracted_findings fb ON fb.id = c.finding_b_id
        WHERE c.finding_a_id = ANY(:finding_ids) AND c.finding_b_id = ANY(:finding_ids)
    """)
    with engine.connect() as conn:
        rows = conn.execute(query, {"finding_ids": finding_ids}).fetchall()
    return [dict(row._mapping) for row in rows]
