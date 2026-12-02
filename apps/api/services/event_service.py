from datetime import datetime

from sqlalchemy.orm import Session

from database.models import Event


def create_event(
    db: Session,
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

    db.add(event)
    db.commit()
    db.refresh(event)

    return event
