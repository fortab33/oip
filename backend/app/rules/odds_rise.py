from ..models import OddsHistory


MIN_RISE_PERCENT = 5.0


def detect_odds_rise(
    history: OddsHistory,
):
    if history.delta_percent is None:
        return None

    if history.delta_percent < MIN_RISE_PERCENT:
        return None

    return {
        "signal_type": "ODDS_RISE",
        "source": history.source,
        "importance": 70,
        "confidence": 90,
        "reason": "odds_rise",
        "payload": {
            "history_id": history.id,
            "match_id": history.match_id,
            "bookmaker_id": history.bookmaker_id,
            "market": history.market,
            "selection": history.selection,
            "previous_odds": history.previous_odds,
            "current_odds": history.current_odds,
            "delta": history.delta,
            "delta_percent": history.delta_percent,
            "movement": history.movement,
            "strength": history.strength,
        },
    }