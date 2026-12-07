def detect_odds_drop(history):
    if history.delta_percent is None:
        return None

    if history.delta_percent > -5.0:
        return None

    confidence = min(
        100,
        int(abs(history.delta_percent) * 10),
    )

    return {
        "signal_type": "ODDS_DROP",
        "source": history.source,
        "importance": 70,
        "confidence": confidence,
        "reason": "odds_drop_detected",
        "payload": {
            "odds_id": history.odds_id,
            "match_id": history.match_id,
            "bookmaker_id": history.bookmaker_id,
            "market": history.market,
            "selection": history.selection,
            "previous_odds": history.previous_odds,
            "current_odds": history.current_odds,
            "delta_percent": history.delta_percent,
        },
    }