from datetime import datetime, timezone

from app.fetchers import hkstp

def make_raw_jobs(job_id: int) -> dict:

    return {
        "id": job_id,
        "job_title": "Software Intern",
        "company": {"company_name": "Acme"},
        "job_level_id": 1,
        "location_id": [24, 44],
        "slug": "Software-Intern",
        "publish_at": "2026-12-30T08:55:39.000000Z",
    }

def test_parse_job():  
    job = hkstp.parse_job(make_raw_jobs(7))

    assert job.job_id == "7"
    assert job.title == "Software Intern"
    assert job.company == "Acme"
    assert job.employment_type == "Internship"
    assert job.location == "Hong Kong, Singapore"
    assert job.posted_at == datetime(2026, 12, 30, 8, 55, 39, tzinfo=timezone.utc)

