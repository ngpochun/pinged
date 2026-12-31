from fastapi import FastAPI
from fetchers import hkstp
from fetchers.job import Job

app = FastAPI()

@app.get("/api/jobs")
def list_jobs() -> list[Job]:
    """Return every HKSTP job as JSON."""
    return hkstp.fetch()

