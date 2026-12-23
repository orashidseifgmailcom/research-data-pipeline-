"""Configuration and database connection.

Job: be the single place that reads environment variables and opens PostgreSQL connections.

Questions to answer yourself:
- Which env vars do you need? (see .env.example)
- How do you make sure the script fails loudly if one is missing?
- Who is responsible for closing the connection: this module or the caller?

Look up: python-dotenv docs, psycopg docs (connections, context managers).
"""

# TODO: write your code here


from dotenv import load_dotenv
import os 

load_dotenv()  # Load environment variables from .env file


values = {
    "SURVEYCTO_SERVER_NAME": os.getenv("SURVEYCTO_SERVER_NAME"),
    "SURVEYCTO_FORM_ID": os.getenv("SURVEYCTO_FORM_ID"),
    "SURVEYCTO_USERNAME": os.getenv("SURVEYCTO_USERNAME"),
    "SURVEYCTO_PASSWORD": os.getenv("SURVEYCTO_PASSWORD")
}

missing = []
for name, value in values.items():
    if value is None:
        missing.append(name)

if missing:
    raise ValueError(f"Environment variables are not set: {', '.join(missing)}")

else:
    SURVEYCTO_SERVER_NAME = values["SURVEYCTO_SERVER_NAME"]
    SURVEYCTO_FORM_ID = values["SURVEYCTO_FORM_ID"]
    SURVEYCTO_USERNAME = values["SURVEYCTO_USERNAME"]
    SURVEYCTO_PASSWORD = values["SURVEYCTO_PASSWORD"]
    