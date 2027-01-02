import re

from app.fetchers.job import Job


def is_internship(job: Job) -> bool:

    if job.employment_type == "Internship":
        return True

    if re.search(r"\b(intern|internship)\b", job.title, re.IGNORECASE):
        return True

    return False