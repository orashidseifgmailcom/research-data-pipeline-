# Research-Data-Pipeline

A small ELT pipeline: SurveyCTO API -> PostgreSQL `raw` schema -> PostgreSQL `clean` schema.

Learning and showcase project. Uses dummy/test data only, never real respondent data.

## Architecture

```
SurveyCTO API -> extract.py -> load_raw.py -> raw.<table> -> clean.py -> clean.<table>
```

TODO: replace this with a proper diagram once the pipeline works.

## Setup

TODO: Python version, virtual environment, installing requirements, creating the database,
copying `.env.example` to `.env`.

## How to run

TODO: the one command that runs the whole pipeline.

## Project layout

| Path | Job |
|---|---|
| `src/extract.py` | Pull submissions from the SurveyCTO API |
| `src/load_raw.py` | Save submissions as received into `raw` |
| `src/clean.py` | Clean `raw` and write to `clean` |
| `src/db.py` | Load config and open database connections |
| `sql/` | Table definitions |
| `tests/` | Tests for the cleaning rules |
| `docs/decisions.md` | Why each choice was made |
| `run_pipeline.py` | Entry point: extract -> raw -> clean |

## Data dictionary (clean layer)

TODO: one row per clean column (name, type, meaning, cleaning rule applied).

## Lessons learned

TODO: fill in as you go. This is the section interviewers read.
