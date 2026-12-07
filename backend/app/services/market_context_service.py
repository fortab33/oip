from sqlalchemy.orm import Session

from ..models import OddsHistory


def get_market_context(
    db: Session,
    *,
    match_id: int,
    market: str,
    selection: str | None = None,
    bookmaker_id: int | None = None,
):
    query = (
        db.query(OddsHistory)
        .filter(
            OddsHistory.match_id == match_id,
            OddsHistory.market == market,
        )
    )

    if selection:
        query = query.filter(
            OddsHistory.selection == selection,
        )

    if bookmaker_id:
        query = query.filter(
            OddsHistory.bookmaker_id == bookmaker_id,
        )

    return (
        query
        .order_by(
            OddsHistory.captured_at.desc(),
        )
        .limit(50)
        .all()
    )


def calculate_market_direction(
    histories: list[OddsHistory],
):
    if not histories:
        return "UNKNOWN"

    drops = 0
    ups = 0

    for item in histories:
        if item.movement == "ODDS_DROP":
            drops += 1

        elif item.movement == "ODDS_UP":
            ups += 1

    if drops > ups:
        return "DOWN"

    if ups > drops:
        return "UP"

    return "STABLE"


def calculate_market_strength(
    histories: list[OddsHistory],
):
    if not histories:
        return 0

    scores = [
        item.sharp_score
        for item in histories
        if item.sharp_score is not None
    ]

    if not scores:
        return 0

    return round(
        sum(scores) / len(scores),
        2,
    )


def analyze_market_context(
    db: Session,
    *,
    match_id: int,
):
    markets = (
        db.query(
            OddsHistory.market,
        )
        .filter(
            OddsHistory.match_id == match_id,
        )
        .distinct()
        .all()
    )

    result = []

    for row in markets:
        market = row[0]

        histories = get_market_context(
            db,
            match_id=match_id,
            market=market,
        )

        direction = calculate_market_direction(
            histories,
        )

        strength = calculate_market_strength(
            histories,
        )

        result.append(
            {
                "market": market,
                "direction": direction,
                "strength": strength,
                "changes": len(histories),
            }
        )

    return result


def compare_markets(
    contexts: list[dict],
):
    if not contexts:
        return {
            "state": "NO_DATA",
            "confidence": 0,
        }

    active = [
        item
        for item in contexts
        if item["strength"] >= 70
    ]

    if len(active) >= 2:

        return {
            "state": "MARKET_CONFIRMATION",
            "confidence": min(
                100,
                int(
                    sum(
                        x["strength"]
                        for x in active
                    )
                    / len(active)
                ),
            ),
            "markets": [
                x["market"]
                for x in active
            ],
        }

    if len(active) == 1:

        return {
            "state": "SINGLE_MARKET_MOVE",
            "confidence": active[0]["strength"],
            "markets": [
                active[0]["market"],
            ],
        }

    return {
        "state": "NO_CLEAR_SIGNAL",
        "confidence": 0,
    }