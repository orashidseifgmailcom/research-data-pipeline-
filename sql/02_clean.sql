-- Clean layer: analysis-ready tables.
--
-- TODO: create the `clean` schema and your clean table(s).
-- Think about: proper column types, primary key, which columns you dropped and why.
-- Repeat groups (if your form has them) usually become their own tables.

CREATE TABLE IF NOT EXISTS clean.households (
    submission_key       TEXT PRIMARY KEY,
    form_version         TEXT,
    survey_date          DATE,
    started_at           TIMESTAMPTZ,
    ended_at             TIMESTAMPTZ,
    submitted_at         TIMESTAMPTZ,
    device_id            TEXT,
    enumerator           TEXT,
    hh_id                TEXT NOT NULL,
    region               TEXT,
    respondent_relation  TEXT,
    hh_size              SMALLINT,
    water_source         TEXT,
    toilet_facility      TEXT,
    food_security        TEXT,
    num_children         SMALLINT,
    review_status        TEXT
);

CREATE TABLE IF NOT EXISTS clean.children (
    submission_key     TEXT NOT NULL
        REFERENCES clean.households(submission_key) ON DELETE CASCADE,
    child_number       SMALLINT NOT NULL,
    sex                TEXT,
    age_months         SMALLINT,
    weight_kg          NUMERIC(5,2),
    height_cm          NUMERIC(5,1),
    muac_cm            NUMERIC(4,1),
    had_illness        BOOLEAN,
    dietary_diversity  SMALLINT,
    qc_flags           TEXT[] NOT NULL DEFAULT '{}',
    PRIMARY KEY (submission_key, child_number)
);