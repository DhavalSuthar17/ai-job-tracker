from fastapi import FastAPI


app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Ai job Tracker is running"}


@app.get("/jobs")
def return_jobs():
    return [{"id" : 1, "company": 
             "Tech Corp", "role" : 
             "Software Engineer", 
             "status": "Applied"}, 
            {"id" : 2, "company": 
             "Data Inc", "role" : 
             "Data Scientist", "status": 
             "Interview Scheduled"}, 
            {"id" : 3, "company": 
             "AI Solutions", "role" : 
             "Machine Learning Engineer", 
             "status": "Offer Received"}]