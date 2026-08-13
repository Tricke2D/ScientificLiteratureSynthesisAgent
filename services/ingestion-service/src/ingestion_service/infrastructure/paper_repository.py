from sqlalchemy import text
from sqlalchemy.engine import Engine
from ingestion_service.domain.paper import Paper

class PaperRepository:
    def __init__(self, engine: Engine):
        self._engine = engine

    def save(self, paper: Paper) -> int:
        query = text("""
            INSERT INTO papers (title, authors, year, filename, raw_text_length)
            VALUES (:title, :authors, :year, :filename, :raw_text_length)
            ON CONFLICT (filename) DO NOTHING
            RETURNING id
        """)
        with self._engine.begin() as conn:
            result = conn.execute(query, {
                "title": paper.title,
                "authors": paper.authors,
                "year": paper.year,
                "filename": paper.filename,
                "raw_text_length": paper.raw_text_length,
            })
            row = result.fetchone()
            return row[0] if row else None