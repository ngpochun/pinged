from fastapi import FastAPI

from app.fetchers import hkstp
from app.fetchers.job import Job

app = FastAPI()

@app.get("/api/jobs")
def list_jobs() -> list[Job]:
    """Return every HKSTP job as JSON."""
    return hkstp.fetch()

