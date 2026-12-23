"""Load raw: save submissions exactly as received into the `raw` schema.

Job: take what extract.py returned and write it to PostgreSQL without changing it.

Questions to answer yourself:
- What columns does the raw table need besides the data itself?
- Will you store each submission as JSONB, or one column per field? Trade-offs?
- Running this twice must not duplicate rows. What makes a row unique?
- How do you record when each row was loaded?

Look up: PostgreSQL docs on INSERT ... ON CONFLICT and JSONB; psycopg docs on parameterized queries.
"""

# TODO: write your code here
import json
from pathlib import Path

def read_json_file(file_path: Path):
    """Read a JSON file and return its contents as a Python object."""
    with file_path.open('r', encoding='utf-8') as file:
        data = json.load(file)
    return data

