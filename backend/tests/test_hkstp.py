from datetime import datetime, timezone

import pytest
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

@pytest.mark.parametrize(
    "ids, expected", 
    [
        ([24], "Hong Kong"),
        ([24, 44], "Hong Kong, Singapore"),
        ([999], "Refer to posting"),
        ([], "Not listed"),
        (None, "Not listed"),
    ]
)
def test_ids_to_names_location(ids, expected):
    assert hkstp._ids_to_names(ids, hkstp.LOCATIONS, "test") == expected

@pytest.mark.parametrize(
    "field, value",
    [
        ("company", {}),
        ("company", None),
        ("publish_at", "abc"),
        
    ],
)
def test_fetch_skips_broken_jobs(monkeypatch, field, value):

    broken = make_raw_jobs(2)
    broken[field] = value

    def fake_fetch_page(client, page):

        return {  
            "data": [make_raw_jobs(1), broken, make_raw_jobs(3)],
            "meta": {"last_page": 1},
        }

    monkeypatch.setattr(hkstp, "_fetch_page", fake_fetch_page)

    jobs = hkstp.fetch()

    assert [job.job_id for job in jobs] == ["1", "3"]