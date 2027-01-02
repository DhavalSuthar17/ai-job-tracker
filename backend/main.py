from fastapi import FastAPI, HTTPException
from database import get_job,get_jobs,create_job, update_status, delete_job
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from psycopg.errors import ForeignKeyViolation

Status = Literal["Saved", "Applied", "Interview Scheduled", "Offer Received", "Rejected"]
class JobIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    company: str = Field(min_length=1, max_length=100)
    role: str = Field(min_length=1, max_length=100)
    status : Status = "Applied"

class JobStatus(BaseModel):
    status : Status


app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Ai job Tracker is running"}

@app.get("/jobs")
def return_jobs(status: Status | None = None):
    return get_jobs(status)
    

@app.get("/jobs/{job_id}")
def return_job(job_id : int):
    job = get_job(job_id)
    if job:
        return job
    raise HTTPException(status_code=404, detail="Job not found")

@app.post("/jobs", status_code=201)
def add_job(job : JobIn):
    return create_job(job)

@app.patch("/jobs/{job_id}")
def update_job(job_id: int, update: JobStatus):
    updated_job = update_status(job_id, update.status)
    if updated_job:
        return updated_job
    raise HTTPException(status_code=404, detail="Job not found")
        
@app.delete("/jobs/{job_id}")
def job_delete(job_id : int):
    try: 
        deleted_job = delete_job(job_id)
    except ForeignKeyViolation:
        raise HTTPException(status_code=409, detail="Job has interview, Deleter them first!")
    if deleted_job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return deleted_job
