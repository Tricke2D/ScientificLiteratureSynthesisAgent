CREATE TABLE papers (
    id              SERIAL PRIMARY KEY,
    title           TEXT NOT NULL,
    authors         TEXT,
    year            INTEGER,
    filename        TEXT NOT NULL UNIQUE,
    raw_text_length INTEGER,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);
