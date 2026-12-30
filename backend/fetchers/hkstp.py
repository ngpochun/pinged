from datetime import datetime
import httpx
from fetchers.job import Job

"""
url = "https://talentapi.hkstp.org/api/position"
response = httpx.get(url, params={"per_page": 20, "page": 1}, timeout=30)
response.raise_for_status()

data = response.json()

print(type(data), len(data))
#<class 'dict'> 3

print(type(data["data"]), len(data["data"]))
#<class 'list'> 20

jobs = data["data"]
print(type(jobs[0]), len(jobs[0]))
#<class 'dict'> 23
"""

JOB_LEVELS = {
    1: "Internship",
    2: "Entry level",
    3: "Associate",
    4: "Mid-Senior level",
    5: "Director",
    6: "Executive",
}

LOCATIONS = {
    24: "Hong Kong",
    23: "China",
    34: "Macau",
    44: "Singapore",
    35: "Malaysia",
}

def _ids_to_names(ids: list[int] | None, lookup: dict[int, str]) -> str:
    if not ids:
        return ""

    names = [lookup.get(i, f"Unknown id: {i}") for i in ids]
    return ", ".join(names)

def parse_job(job: dict) -> Job:
    return Job(
        job_id=str(job["id"]),
        company=job["company"]["company_name"],
        title=job["job_title"],
        employment_type=JOB_LEVELS.get(job["job_level_id"], "Unknown job level"),
        location=_ids_to_names(job["location_id"], LOCATIONS),
        abs_url=f"https://talentjobseeker.hkstp.org/job/{job["id"]}/{job["slug"]}",
        posted_at=datetime.fromisoformat(job["publish_at"]),
        updated_at=None,
        source="hkstp",
    )

    pass

def fetch() -> list[Job]:
    url = "https://talentapi.hkstp.org/api/position"
    response = httpx.get(url, params={"per_page": 20, "page": 1}, timeout=30)
    response.raise_for_status()

    data = response.json()
    jobs = data["data"]
    postings = []

    for job in jobs:
        posting = parse_job(job)
        postings.append(posting)

    return postings