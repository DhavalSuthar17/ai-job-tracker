from fastapi import FastAPI, HTTPException
from database import get_job,get_jobs,create_job
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal

class JobIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    company: str = Field(min_length=1, max_length=100)
    role: str = Field(min_length=1, max_length=100)
    status : Literal["Saved", "Applied", "Interview Scheduled", "Offer Received", "Rejected"]= "Applied" 


app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Ai job Tracker is running"}

@app.get("/jobs")
def return_jobs():
    return get_jobs()
    

@app.get("/jobs/{job_id}")
def return_job(job_id : int):
    job = get_job(job_id)
    if job:
        return job
    raise HTTPException(status_code=404, detail="Job not found")

@app.post("/jobs", status_code=201)
def add_job(job : JobIn):
    return create_job(job)
        


