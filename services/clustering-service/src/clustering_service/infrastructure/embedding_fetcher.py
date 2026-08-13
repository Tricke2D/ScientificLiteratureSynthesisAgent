import numpy as np
from sqlalchemy import text
from sqlalchemy.engine import Engine
from pgvector.psycopg import register_vector

def fetch_findings_with_embedding(engine: Engine):
    with engine.connect() as conn:
        register_vector(conn.connection.driver_connection)
        query = text("""
            SELECT id, claim_text, embedding
            FROM extracted_findings
            WHERE embedding IS NOT NULL
            ORDER BY id
        """)
        rows = conn.execute(query).fetchall()

    finding_ids = [row[0] for row in rows]
    claim_texts = [row[1] for row in rows]
    embeddings = np.array([row[2] for row in rows])

    return finding_ids, claim_texts, embeddings