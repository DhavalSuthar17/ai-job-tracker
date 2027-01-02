import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()
database_url = os.getenv("DATABASE_URL")

def get_jobs(status):
    with psycopg.connect(database_url, row_factory=dict_row) as conn:
        if status:
            return conn.execute("SELECT * FROM jobs WHERE status = %s ORDER BY id;", (status,)).fetchall()
        return conn.execute("SELECT * FROM jobs ORDER BY id;").fetchall()

def get_job(job_id):
    with psycopg.connect(database_url, row_factory=dict_row) as conn:
        return conn.execute("SELECT * FROM jobs WHERE id = %s", (job_id,)).fetchone()

def create_job(job):
    with psycopg.connect(database_url, row_factory=dict_row) as conn:
        return conn.execute("INSERT INTO jobs (company, role, status) VALUES (%s, %s, %s) RETURNING *", (job.company, job.role, job.status)).fetchone()

def update_status(job_id, status):
    with psycopg.connect(database_url,row_factory=dict_row) as conn:
        return conn.execute("UPDATE jobs SET status = %s WHERE id = %s RETURNING *", (status, job_id)).fetchone()

def delete_job(job_id):
    with psycopg.connect(database_url, row_factory=dict_row) as conn:
        return conn.execute("DELETE FROM jobs WHERE id = %s RETURNING *", (job_id,)).fetchone()