CREATE TABLE synthesis_report (
    id                     SERIAL PRIMARY KEY,
    topic                  TEXT NOT NULL,
    consensus_summary      TEXT,
    contradiction_summary  TEXT,
    gap_identified         TEXT,
    created_at             TIMESTAMPTZ NOT NULL DEFAULT now()
);
