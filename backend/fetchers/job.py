from dataclasses import dataclass
from datetime import datetime

@dataclass
class Job:
    job_id: str
    company: str
    title: str
    employment_type: str
    location: str
    url: str
    posted_at: datetime
    updated_at: datetime