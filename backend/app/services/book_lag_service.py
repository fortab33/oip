from datetime import timedelta

from sqlalchemy.orm import Session

from ..models import OddsHistory


BOOK_LAG_WINDOW_MINUTES = 30
MIN_LAG_MINUTES = 3


def get_market_history(
    db: Session,
    history: OddsHistory,
):
    since = history.captured_at - timedelta(
        minutes=BOOK_LAG_WINDOW_MINUTES,
    )

    return (
        db.query(OddsHistory)
        .filter(
            OddsHistory.match_id == history.match_id,
            OddsHistory.market == history.market,
            OddsHistory.selection == history.selection,
            OddsHistory.movement == history.movement,
            OddsHistory.captured_at >= since,
            OddsHistory.captured_at <= history.captured_at,
        )
        .order_by(
            OddsHistory.captured_at.asc(),
        )
        .all()
    )


def detect_book_lag(
    db: Session,
    history: OddsHistory,
):
    histories = get_market_history(
        db,
        history,
    )

    if len(histories) < 2:
        return None

    leader = histories[0]

    if leader.bookmaker_id == history.bookmaker_id:
        return None

    lag_minutes = (
        history.captured_at - leader.captured_at
    ).total_seconds() / 60

    if lag_minutes < MIN_LAG_MINUTES:
        return None

    importance = min(
        100,
        int(
            history.sharp_score * 0.6
            + lag_minutes * 2
        ),
    )

    return {
        "signal_type": "BOOK_LAG",
        "source": history.source,
        "importance": importance,
        "confidence": importance,
        "reason": "book_lag_detected",
        "payload": {
            "match_id": history.match_id,
            "market": history.market,
            "selection": history.selection,
            "movement": history.movement,
            "leader_bookmaker_id": leader.bookmaker_id,
            "lagging_bookmaker_id": history.bookmaker_id,
            "leader_history_id": leader.id,
            "lag_history_id": history.id,
            "lag_minutes": round(
                lag_minutes,
                2,
            ),
            "leader_sharp_score": leader.sharp_score,
            "lagging_sharp_score": history.sharp_score,
        },
    }