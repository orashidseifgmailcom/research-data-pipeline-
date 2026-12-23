from pathlib import Path
import os

from dotenv import load_dotenv, find_dotenv

from psycopg.types.json import Jsonb

from src.lake.load_raw import read_json_file
from src.utils.db_connection import connect_to_database


load_dotenv(find_dotenv())

def load_data(data: dict, source_file: str, form_id: str):
    with connect_to_database() as conn:
        with conn.cursor() as cursor:
            for submission in data:
                # Assuming 'submission_key' is a unique identifier for each submission
                cursor.execute(
                    """
                    INSERT INTO raw.submissions (submission_key, form_id, payload, source_file)
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (submission_key) DO UPDATE SET form_id = EXCLUDED.form_id, payload = EXCLUDED.payload, source_file = EXCLUDED.source_file, loaded_at = EXCLUDED.loaded_at;
                    """,
                    (
                        submission['KEY'],
                        form_id,
                        Jsonb(submission),
                        source_file,
                    )
                )
    print(f"Loaded {len(data)} submissions into the database.")

if __name__ == "__main__":
    load_data(
        data=read_json_file(Path("data/raw") / "submissions_2026-11-27_11-08-23.json"),
        source_file="submissions_2026-11-27_11-08-23.json", 
        form_id= os.environ['SURVEYCTO_FORM_ID']
        )
