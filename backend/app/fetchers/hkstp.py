from datetime import datetime
import httpx

from app.fetchers.job import Job

import logging

# Example
"""
url = "https://talentapi.hkstp.org/api/position"
response = httpx.get(url, params={"per_page": 20, "page": 1}, timeout=30)
response.raise_for_status()

data = response.json()

print(type(data), len(data))
# <class 'dict'> 3

print(type(data["data"]), len(data["data"]))
# <class 'list'> 20

jobs = data["data"]
print(type(jobs[0]), len(jobs[0]))
# <class 'dict'> 23

print(data["meta"]["last_page"])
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
    46: "Taiwan",
    63: "Italy",
    72: "Switzerland",
    73: "United Kingdom",
    78: "Canada",
    94: "United States",
}

URL = "https://talentapi.hkstp.org/api/position"
PER_PAGE = 100
logger = logging.getLogger(__name__)

def _ids_to_names(ids: list[int] | None, lookup: dict[int, str], label: str) -> str:
    if not ids:
        logger.warning("%s: no ids", label)
        return "Not listed"

    names = []

    for i in ids:
        if i in lookup:
            names.append(lookup.get(i))
        else:
            logger.warning("%s: unknown id %s", label, i)

    return ", ".join(names) or "Refer to posting"

def parse_job(job: dict) -> Job:
    
    return Job(
        job_id=str(job["id"]),
        company=job["company"]["company_name"],
        title=job["job_title"],
        employment_type=_ids_to_names([job["job_level_id"]], JOB_LEVELS, f"HKSTP job {job["id"]} employment_type"),
        location=_ids_to_names(job["location_id"], LOCATIONS, f"HKSTP job {job["id"]} location"),
        abs_url=f"https://talentjobseeker.hkstp.org/job/{job["id"]}/{job["slug"]}",
        posted_at=datetime.fromisoformat(job["publish_at"]),
        updated_at=None,
        source="hkstp",
    )

def _fetch_page(client: httpx.Client, page: int) -> dict:
    response = client.get(URL, params={"per_page": PER_PAGE, "page": page})
    response.raise_for_status()
    return response.json()

def fetch() -> list[Job]:
    postings = []
    page = 1

    with httpx.Client(timeout=30) as client:

        while True:
            data = _fetch_page(client, page)

            for job in data["data"]:
                try:
                    postings.append(parse_job(job))
                except (KeyError, TypeError, ValueError) as error:
                    logger.warning("HKSTP job %s skipped: %r", job.get("id"), error)
            
            if page >= data["meta"]["last_page"]:
                break
            
            page += 1

    return postings