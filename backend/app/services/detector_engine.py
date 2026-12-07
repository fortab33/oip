from app.models.event import Event
from app.models.odds_history import OddsHistory


DROP_THRESHOLD = -5.0
RISE_THRESHOLD = 5.0


def detect(history: OddsHistory) -> Event | None:
    """
    Analizuje pojedynczy wpis OddsHistory i zwraca Event,
    jeśli wykryto istotną zmianę kursu.
    """

    movement = None
    importance = 50
    confidence = 90

    if history.delta_percent <= DROP_THRESHOLD:
        movement = "ODDS_DROP"

    elif history.delta_percent >= RISE_THRESHOLD:
        movement = "ODDS_RISE"

    if movement is None:
        return None

    return Event(
        event_type=movement,
        match_id=history.match_id,
        league_id=None,
        importance=importance,
        confidence=confidence,
        payload={
            "history_id": history.id,
            "bookmaker_id": history.bookmaker_id,
            "market": history.market,
            "selection": history.selection,
            "previous_odds": history.previous_odds,
            "current_odds": history.current_odds,
            "delta": history.delta,
            "delta_percent": history.delta_percent,
            "strength