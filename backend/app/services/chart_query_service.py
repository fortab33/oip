from sqlalchemy.orm import Session

from ..models import OddsHistory


def get_chart_data(
    db: Session,
    *,
    match_id: int,
    market: str,
    selection: str | None = None,
    line: float | None = None,
    period: str = "FT",
    bookmaker_ids: list[int] | None = None,
):
    query = (
        db.query(OddsHistory)
        .filter(
            OddsHistory.match_id == match_id,
            OddsHistory.market == market,
            OddsHistory.period == period,
        )
    )

    if selection is not None:
        query = query.filter(
            OddsHistory.selection == selection,
        )

    if line is not None:
        query = query.filter(
            OddsHistory.line == line,
        )

    if bookmaker_ids:
        query = query.filter(
            OddsHistory.bookmaker_id.in_(bookmaker_ids),
        )

    history = (
        query
        .order_by(
            OddsHistory.captured_at.asc(),
        )
        .all()
    )

    series = {}

    for item in history:
        bookmaker_key = str(item.bookmaker_id)

        if bookmaker_key not in series:
            series[bookmaker_key] = {
                "bookmaker_id": item.bookmaker_id,
                "points": [],
            }

        series[bookmaker_key]["points"].append(
            {
                "time": item.captured_at,
                "odds": item.current_odds,
                "movement": item.movement,
                "sharp_score": item.sharp_score,
                "strength": item.strength,
                "velocity": item.velocity,
            }
        )

    return {
        "market": market,
        "selection": selection,
        "line": line,
        "period": period,
        "series": list(series.values()),
    }