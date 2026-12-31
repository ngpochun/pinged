from dataclasses import dataclass
from datetime import datetime

@dataclass
class Job:
    job_id: str
    company: str
    title: str
    location: str
    employment_type: str
    abs_url: str
    posted_at: datetime
    source: str
    updated_at: datetime | None = None