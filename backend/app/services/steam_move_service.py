from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from ..models import OddsHistory


STEAM_WINDOW_MINUTES = 15


def get_recent_market_moves(
    db: Session,
    history: OddsHistory,
):
    since = history.captured_at - timedelta(
        minutes=STEAM_WINDOW_MINUTES,
    )

    return (
        db.query(OddsHistory)
        .filter(
            OddsHistory.match_id == history.match_id,
            OddsHistory.market == history.market,
            OddsHistory.selection == history.selection,
            OddsHistory.captured_at >= since,
            OddsHistory.captured_at <= history.captured_at,
            OddsHistory.movement == history.movement,
        )
        .all()
    )


def calculate_steam_score(
    histories: list[OddsHistory],
):
    if not histories:
        return 0

    bookmakers = {
        h.bookmaker_id
        for h in histories
    }

    bookmaker_count = len(bookmakers)

    avg