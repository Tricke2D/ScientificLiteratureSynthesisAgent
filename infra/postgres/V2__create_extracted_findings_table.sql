CREATE TABLE extracted_findings (
    id                     SERIAL PRIMARY KEY,
    paper_id               INTEGER NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
    claim_text             TEXT NOT NULL,
    methodology_summary    TEXT,
    sample_size            INTEGER,
    region                 TEXT,
    limitation_text        TEXT,
    embedding              VECTOR(768),
    created_at             TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_extracted_findings_embedding
    ON extracted_findings USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);
