from database.models import MarketEvent


def create_event(
    db,
    *,
    event_type,
    source,
    bookmaker=None,
    market=None,
    selection=None,
    importance=0,
    confidence=0,
    observed_at=None,
    payload=None,
):

    event = MarketEvent(
        event_type=event_type,
        source=source,
        bookmaker=bookmaker,
        market=market,
        selection=selection,
        importance=importance,
        confidence=confidence,
        observed_at=observed_at,
        payload=payload,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event