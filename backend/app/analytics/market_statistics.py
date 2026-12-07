from statistics import mean, median, pstdev

from ..models import OddsHistory


def _get_odds_value(value):

    if value is None:
        return None

    if hasattr(value, "odds"):
        return float(value.odds)

    return float(value)



def _values(
    histories: list[OddsHistory],
):

    values = []

    for h in histories:

        value = _get_odds_value(
            h.current_odds
        )

        if value is not None:
            values.append(value)

    return values



def average_odds(
    histories: list[OddsHistory],
):

    values = _values(histories)

    if not values:
        return 0.0

    return round(
        mean(values),
        4,
    )



def median_odds(
    histories: list[OddsHistory],
):

    values = _values(histories)

    if not values:
        return 0.0

    return round(
        median(values),
        4,
    )



def minimum_odds(
    histories: list[OddsHistory],
):

    values = _values(histories)

    if not values:
        return 0.0

    return min(values)



def maximum_odds(
    histories: list[OddsHistory],
):

    values = _values(histories)

    if not values:
        return 0.0

    return max(values)



def odds_range(
    histories: list[OddsHistory],
):

    values = _values(histories)

    if not values:
        return 0.0

    return round(
        max(values) - min(values),
        4,
    )



def standard_deviation(
    histories: list[OddsHistory],
):

    values = _values(histories)

    if len(values) < 2:
        return 0.0

    return round(
        pstdev(values),
        4,
    )



def volatility_score(
    histories: list[OddsHistory],
):

    deviation = standard_deviation(
        histories,
    )

    if deviation >= 0.50:
        return 100

    if deviation >= 0.30:
        return 80

    if deviation >= 0.20:
        return 60

    if deviation >= 0.10:
        return 40

    if deviation >= 0.05:
        return 20

    return 0



def statistics(
    histories: list[OddsHistory],
):

    return {

        "average_odds": average_odds(
            histories,
        ),

        "median_odds": median_odds(
            histories,
        ),

        "minimum_odds": minimum_odds(
            histories,
        ),

        "maximum_odds": maximum_odds(
            histories,
        ),

        "odds_range": odds_range(
            histories,
        ),

        "standard_deviation": standard_deviation(
            histories,
        ),

        "volatility_score": volatility_score(
            histories,
        ),
    }