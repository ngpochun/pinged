from datetime import datetime
import httpx

from app.fetchers.job import Job

#Example
"""
url = "https://boards-api.greenhouse.io/v1/boards/janestreet/jobs"
response = httpx.get(url, timeout=30)
response.raise_for_status()

data = response.json()
print(type(data), len(data))
#<class 'dict'> 2

jobs = data["jobs"]
print(type(jobs), len(jobs))
#<class 'list'> 212

job = jobs[0]
print(type(job), len(job))
#<class 'dict'> 14


metadata = job["metadata"]
print(type(metadata), len(metadata))
#<class 'list'> 5
"""

def parse_job(job: dict) -> Job:
    return Job(
        job_id=str(job["id"]),
        company=job["company_name"],
        title=job["title"],
        employment_type=job["metadata"][0]["value"],
        location=job["location"]["name"],
        abs_url=job["absolute_url"],
        posted_at=datetime.fromisoformat(job["first_published"]),
        updated_at=datetime.fromisoformat(job["updated_at"]),
        source="greenhouse",
    )    

def fetch(board_token: str) -> list[Job]:
    url = f"https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs"
    response = httpx.get(url, timeout=30)
    response.raise_for_status()
    
    data = response.json()
    jobs = data["jobs"]
    postings = []

    for job in jobs:
        posting = parse_job(job)
        postings.append(posting)
    
    return postings

