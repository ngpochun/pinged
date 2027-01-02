from fastapi import FastAPI

from app.fetchers import hkstp
from app.fetchers.job import Job
from app.filters import is_internship

app = FastAPI()

@app.get("/api/jobs")
def list_jobs() -> list[Job]:

    internships = [job for job in hkstp.fetch() if is_internship(job)]

    return {"jobs": internships}
