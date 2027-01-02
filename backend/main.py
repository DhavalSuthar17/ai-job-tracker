from fastapi import FastAPI, HTTPException
from database import get_jobs


app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Ai job Tracker is running"}

@app.get("/jobs")
def return_jobs():
    return get_jobs()
    

@app.get("/jobs/{job_id}")
def return_job(job_id : int):
    if get_jobs(job_id):
        return get_jobs(job_id)
    raise HTTPException(status_code=404, detail="Job not found")
        


