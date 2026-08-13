CREATE TABLE finding_clusters (
    id            SERIAL PRIMARY KEY,
    topic_label   TEXT NOT NULL,
    finding_ids   INTEGER[] NOT NULL DEFAULT '{}',
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
