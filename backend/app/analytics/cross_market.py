from sqlalchemy.orm import Session

from ..models import OddsHistory


CROSS_MARKET_WINDOW_MINUTES = 30


def get_related_market_histories(
    db: Session,
    history: OddsHistory,
):
    """
    Pobiera ostatnie zmiany innych rynków
    dla tego samego meczu.
    """

    from datetime import timedelta

    since = history.captured_at - timedelta(
        minutes=CROSS_MARKET_WINDOW_MINUTES
    )

    return (
        db.query(OddsHistory)
        .filter(
            OddsHistory.match_id == history.match_id,
            OddsHistory.market != history.market,
            OddsHistory.captured_at >= since,
            OddsHistory.captured_at <= history.captured_at,
        )
        .order_by(
            OddsHistory.captured_at.asc()
        )
        .all()
    )


def calculate_market_direction(
    histories: list[OddsHistory],
):
    if not histories:
        return "FLAT"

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

    return "FLAT"


def calculate_market_strength(
    histories: list[OddsHistory],
):
    if not histories:
        return 0


    scores = []

    for item in histories:

        if item.sharp_score is not None:
            scores.append(
                item.sharp_score
            )


    if not scores:
        return 0


    return round(
        sum(scores) / len(scores),
        2,
    )


def build_cross_market_context(
    db: Session,
    history: OddsHistory,
):
    related = get_related_market_histories(
        db,
        history,
    )


    markets = {}


    for item in related:

        if item.market not in markets:
            markets[item.market] = []


        markets[item.market].append(
            item
        )


    analysis = []


    for market, histories in markets.items():

        analysis.append(
            {
                "market": market,
                "direction": calculate_market_direction(
                    histories
                ),
                "strength": calculate_market_strength(
                    histories
                ),
                "changes": len(histories),
            }
        )


    return analysis


def calculate_cross_market_confirmation(
    context: list[dict],
):
    if not context:
        return {
            "state": "NO_DATA",
            "confidence": 0,
        }


    active = [
        item
        for item in context
        if item["strength"] >= 70
    ]


    if len(active) >= 2:

        return {
            "state": "MARKET_CONFIRMATION",
            "confidence": min(
                100,
                round(
                    sum(
                        x["strength"]
                        for x in active
                    )
                    /
                    len(active)
                ),
            ),
            "markets": [
                x["market"]
                for x in active
            ],
        }


    if len(active) == 1:

        return {
            "state": "SINGLE_MARKET_PRESSURE",
            "confidence": active[0]["strength"],
            "markets": [
                active[0]["market"]
            ],
        }


    return {
        "state": "NO_CONFIRMATION",
        "confidence": 0,
    }