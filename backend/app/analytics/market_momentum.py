from ..models import OddsHistory


def calculate_direction(
    histories: list[OddsHistory],
):
    if len(histories) < 2:
        return "UNKNOWN"

    first = histories[0].current_odds
    last = histories[-1].current_odds

    if last < first:
        return "DOWN"

    if last > first:
        return "UP"

    return "FLAT"


def calculate_change(
    histories: list[OddsHistory],
):
    if len(histories) < 2:
        return 0.0

    return round(
        histories[-1].current_odds
        - histories[0].current_odds,
        4,
    )


def calculate_change_percent(
    histories: list[OddsHistory],
):
    if len(histories) < 2:
        return 0.0

    first = histories[0].current_odds
    last = histories[-1].current_odds

    if first == 0:
        return 0.0

    return round(
        ((last - first) / first) * 100,
        2,
    )


def calculate_momentum_score(
    change_percent: float,
):
    value = abs(change_percent)

    if value >= 20:
        return 100

    if value >= 15:
        return 90

    if value >= 10:
        return 75

    if value >= 5:
        return 50

    if value >= 2:
        return 25

    return 0


def calculate_strength(
    momentum_score: int,
):
    if momentum_score >= 90:
        return "VERY_STRONG"

    if momentum_score >= 70:
        return "STRONG"

    if momentum_score >= 40:
        return "MEDIUM"

    if momentum_score >= 20:
        return "WEAK"

    return "NONE"


def momentum(
    histories: list[OddsHistory],
):
    direction = calculate_direction(
        histories,
    )

    change = calculate_change(
        histories,
    )

    change_percent = calculate_change_percent(
        histories,
    )

    momentum_score = calculate_momentum_score(
        change_percent,
    )

    strength = calculate_strength(
        momentum_score,
    )

    return {
        "direction": direction,
        "change": change,
        "change_percent": change_percent,
        "momentum_score": momentum_score,
        "strength": strength,
    }