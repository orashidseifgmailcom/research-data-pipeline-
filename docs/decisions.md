# Design decisions

One short entry per decision: what you chose, what else you considered, why.

## Template

### Decision: <title>
- **Date:**
- **Chosen:**
- **Alternatives considered:**
- **Why:**

## Log

### Decision: Separate raw and clean schemas
- **Date:** 2026-11-24
- **Chosen:** Two PostgreSQL schemas, `raw` and `clean`
- **Alternatives considered:** One schema with two tables; cleaning in memory only
- **Why:** Raw stays untouched, so cleaning can be re-run after fixing a bug without calling the API again.
