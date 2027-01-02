from datetime import datetime, timezone

import pytest

from app.fetchers.job import Job
from app.filters import is_internship

def make_job(title: str, employment_type: str) -> Job:
    return Job(
        job_id="1",
        company="Jane Street",
        title=title,
        employment_type=employment_type,
        location="Hong Kong",
        abs_url="https://example.com",
        posted_at=datetime(2026, 12, 30, tzinfo=timezone.utc),
        updated_at=None,
        source="test",
    )

@pytest.mark.parametrize(
    "title, employment_type, expected",
    [
        ("Software Developer Intern", "Internship", True),
        ("Software Developer", "Internship", True),
        ("Software & AI Engineering Intern", "Entry level", True),
        ("Full Stack Developer Internship", "Entry level", True),
        ("IT Internship", "Entry level", True),
        ("Robot R&D Engineer", "Entry level", False),
        ("International Technology and Standard Development Manager", "Mid-Senior level", False),
    ],
)
def test_is_internship(title, employment_type, expected):
    assert is_internship(make_job(title, employment_type)) == expected