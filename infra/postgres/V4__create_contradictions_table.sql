CREATE TABLE contradictions (
    id                    SERIAL PRIMARY KEY,
    finding_a_id          INTEGER NOT NULL REFERENCES extracted_findings(id) ON DELETE CASCADE,
    finding_b_id          INTEGER NOT NULL REFERENCES extracted_findings(id) ON DELETE CASCADE,
    contradiction_type    TEXT,
    possible_explanation  TEXT,
    created_at            TIMESTAMPTZ NOT NULL DEFAULT now()
);
