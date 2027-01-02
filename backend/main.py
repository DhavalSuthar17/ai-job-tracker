from fastapi import FastAPI, HTTPException
from database import get_jobs


app = FastAPI()

jobs = [{"id" : 1, "company": "Tech Corp", "role" : "Software Engineer", "status": "Applied"}, 
            {"id" : 2, "company": "Data Inc", "role" : "Data Scientist", "status": "Interview Scheduled"}, 
            {"id" : 3, "company": "AI Solutions", "role" : "Machine Learning Engineer", "status": "Offer Received"}]


@app.get("/")
def home():
    return {"message" : "Ai job Tracker is running"}

@app.get("/jobs")
def return_jobs():
    jobs = get_jobs()
    return jobs

@app.get("/jobs/{job_id}")
def return_job(job_id : int):
    for job in jobs:
        if job["id"] == job_id:
            return job
    raise HTTPException(status_code=404, detail="Job not found")
        


