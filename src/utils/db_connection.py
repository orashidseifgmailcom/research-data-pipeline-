import os

import psycopg
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())


def connect_to_database():
    """Open and return a PostgreSQL connection using settings from .env.

    The caller is responsible for closing it (use a `with` block).
    """
    return psycopg.connect(
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
    )