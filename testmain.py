from fastapi import FastAPI,Body,HTTPException
Appl=FastAPI()
from pydantic import BaseModel,Field

listjobs=[]

class Jobcreate(BaseModel):
    company: str = Field(min_length=1)
    role: str =Field(min_length=1)
    status: str="Applied"

@Appl.post("/jobs_list")
def save_jobs(job: Jobcreate):
    job_data=job.model_dump()
    #job_id=len(listjobs)+1
    job_id=max((job["id"] for job in listjobs),default=0)+1
    job_data["id"]=job_id
    listjobs.append(job_data)
    return{
        "message":"job created successfully",
        "job_id":job_data
    }

@Appl.get("/jobs_list")
def get_all_jobs():
    return{
        "message":"Successfully retrieve the jobs data",
        "List of jobs":listjobs
    }

@Appl.get("/jobs_list/{job_id}")
def get_single_job(job_id:int):
    for job in listjobs:
        if job["id"]==job_id:
            return{
                "message":" Id matched Successfully",
                "job":job
            }
    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )

@Appl.put("/jobs_list/{job_id}")
def update_job(job_id:int,up_data:Jobcreate):
    for job in listjobs:
        if job["id"]==job_id:
            job.update(up_data.model_dump())
            return{
                "message":"details updated successfully",
                "updated_details":job
            }
    raise HTTPException(
        status_code=404,
        detail="job not found"
    )

@Appl.delete("/jobs_list/{job_id}")
def delete_job(job_id:int):
    for job in listjobs:
        if job["id"]==job_id:
            listjobs.remove(job)
            return{
                "message":"job deleted successfully"
            }
    raise HTTPException(
        status_code=404,
        detail="job not found"
    )
#--------------------------------------------
@Appl.post("/jobpost")
def createjobpost(job: Jobcreate):
    return {
        "job":job
    }

@Appl.get("/")
def home():
    return{
        "message":"welcome to job tracker api"
    }

@Appl.get("/jobs/{job_id}")
def jobID(job_id:int):
    return{
        "job_id":job_id,
        "message":"job details fetched"
    }

@Appl.get("/jobs")
def list_jobs(status: str ="all"):
    return{
        "status":status,
        "message":"jobs filtered successfully"
    }

@Appl.get("/search")
def search_jobs(status: str = "all", limit: int=10):
    return {
        "status":status,
        "limit":limit
    }

@Appl.get("/filter")
def fliter_job(status: str):
    return{
        "status":status
    }

@Appl.post("/jobs")
def create_jobs(job:dict = Body(...)):
    return{
        "message":"job received successfully",
        "job":job
    }

