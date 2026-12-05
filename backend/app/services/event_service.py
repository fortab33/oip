from sqlalchemy.orm import Session

from ..models import Event


def create_event(
    db: Session,
    *,
    event_type: str,
    source: str,
    league_id: int | None = None,
    importance: int = 0,
    confidence: int = 100,
    payload: dict | None = None,
) -> Event:

    event = Event(
        event_type=event_type,
        source=source,
        league_id=league_id,
        importance=importance,
        confidence=confidence,
        payload=payload or {},
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event