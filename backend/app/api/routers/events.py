from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...schemas import (
    EventCreate,
    EventResponse,
)
from ...services.event_service import create_event
from ...models import Event


router = APIRouter(
    prefix="/events",
    tags=["Events"],
)


@router.post(
    "",
    response_model=EventResponse,
)
def create_event_endpoint(
    payload: EventCreate,
    db: Session = Depends(get_db),
):
    return create_event(
        db,
        event_type=payload.event_type,
        source=payload.source,
        league_id=payload.league_id,
        importance=payload.importance,
        confidence=payload.confidence,
        payload=payload.payload,
    )


@router.get(
    "",
    response_model=list[EventResponse],
)
def get_events(
    db: Session = Depends(get_db),
):
    return (
        db.query(Event)
        .order_by(Event.created_at.desc())
        .all()
    )