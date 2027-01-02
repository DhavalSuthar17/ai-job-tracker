import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()
database_url = os.getenv("DATABASE_URL")

def get_jobs():
    with psycopg.connect(database_url, row_factory=dict_row) as conn:
        return conn.execute("SELECT * FROM jobs ORDER BY id;").fetchall()

def get_jobs(id):
    with psycopg.connect(database_url, row_factory=dict_row) as conn:
        return conn.execute(f"SELECT * FROM jobs WHERE id = %s", (id,)).fetchone()
   