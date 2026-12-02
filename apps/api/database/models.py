from dataclasses import dataclass
from datetime import datetime


@dataclass
class Event:
    id: int
    event_type: str
    source: str
    created_at: datetime
    data: dict
