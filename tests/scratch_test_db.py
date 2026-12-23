from src.utils.db_connection import connect_to_database

with connect_to_database() as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT version();")
        print("Connected:", cursor.fetchone()[0])