from datetime import datetime

from database.models import Event


def create_event(
    event_type: str,
    source: str,
    data: dict
):

    event = Event(
        event_type=event_type,
        source=source,
        created_at=datetime.utcnow(),
        data=data
    )

    return event
