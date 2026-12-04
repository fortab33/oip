from sqlalchemy.orm import Session

from ..models import Event


def create_event(
    db: Session,
    *,
    event_type: str,
    source: str,
    importance: int = 0,
    confidence: int = 100,
    payload: dict | None = None,
) -> Event:

    event = Event(
        event_type=event_type,
        source=source,
        importance=importance,
        confidence=confidence,
        payload=payload or {},
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event