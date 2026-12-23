-- Raw layer: data exactly as received from SurveyCTO.
--
-- TODO: create the `raw` schema and your raw table(s).
-- Think about: primary key, load timestamp, form id, JSONB vs one column per field.
-- Look up: PostgreSQL docs on CREATE SCHEMA, CREATE TABLE, constraints, JSONB.

CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS clean;

CREATE TABLE IF NOT EXISTS raw.submissions (
    submission_key  TEXT PRIMARY KEY,   -- SurveyCTO KEY
    form_id         TEXT NOT NULL,      -- from config, not in the record
    payload         JSONB NOT NULL,     -- record exactly as received
    source_file     TEXT NOT NULL,
    loaded_at       TIMESTAMPTZ NOT NULL DEFAULT now()
);



