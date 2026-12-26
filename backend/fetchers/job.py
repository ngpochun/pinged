from dataclasses import dataclass
from datetime import datetime

@dataclass
class Job:
    source: str
    title: str
    company: str
    location: str
    url: str
    posted_at: datetime