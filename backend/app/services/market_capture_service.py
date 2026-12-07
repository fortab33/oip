from sqlalchemy.orm import Session

from ..models import Event
from ..services.bookmaker_service import get_or_create_bookmaker
from ..services.match_service import get_or_create_match
from ..services.odds_service import get_or_create_odds


def save_event(
    db: Session,
    normalized_event: dict,
):
    payload = normalized_event.copy()

    payload.pop(
        "start_time",
        None,
    )

    event = Event(
        event_type="market_update",
        source=normalized_event.get(
            "provider",
            "unknown",
        ),
        importance=0,
        confidence=100,
        payload=payload,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


def capture_market(
    db: Session,
    data: dict,
):

    print(
        "[CAPTURE_MARKET]",
        data,
    )
  
    bookmaker = get_or_create_bookmaker(
        db,
        data.get(
            "bookmaker",
            "unknown",
        ),
    )

    match = get_or_create_match(
        db,
        league_id=1,
        home_team=data.get(
            "home_team",
            "unknown",
        ),
        away_team=data.get(
            "away_team",
            "unknown",
        ),
        start_time=data.get(
            "start_time",
        ),
    )

    odds = get_or_create_odds(
        db,
        match_id=match.id,
        bookmaker_id=bookmaker.id,
        market=data.get(
            "market",
        ),
        selection=data.get(
            "selection",
        ),
        odds_value=data.get(
            "odds",
        ),
    )

    return {
        "match_id": match.id,
        "bookmaker_id": bookmaker.id,
        "odds_id": odds.id,
    }