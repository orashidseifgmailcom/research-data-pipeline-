"""Clean: read from `raw`, fix the data, write to `clean`.

Job: apply cleaning rules. Keep each rule a small, separate function so it can be tested.

Write your rules on paper first. Ideas to consider:
- Column names: consistent, lowercase, no group prefixes
- Types: dates, integers, decimals, booleans
- Missing values and special codes (e.g. -999, "don't know")
- Duplicates (same submission appearing twice or edited)
- Impossible values (ages, dates in the future)
- Identifiers (names, phone numbers, GPS): drop, hash, or keep? Decide and document.

Look up: pandas docs (to_datetime, to_numeric, drop_duplicates, isna).
"""

# TODO: write your code here
