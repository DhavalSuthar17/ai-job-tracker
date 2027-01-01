import os

import psycopg
from dotenv import load_dotenv

load_dotenv()
database_url = os.getenv("DATABASE_URL")

with psycopg.connect(database_url) as conn:
    rows = conn.execute("SELECT company, status FROM jobs ORDER BY id;").fetchall()



for row in rows:
    print(f'{row[0]} - {row[1]}')
   