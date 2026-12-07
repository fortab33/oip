def calculate_delta_score(
    delta_percent: float,
):
    value = abs(delta_percent)

    if value >= 15:
        return 30

    if value >= 10:
        return 25

    if value >= 5:
        return 15

    if value >= 2:
        return 8

    return 0


def calculate_velocity_score(
    velocity: str,
):
    if velocity == "HIGH":
        return 30

    if velocity == "MEDIUM":
        return 20

    if velocity == "LOW":
        return 10

    return 0


def calculate_bookmaker_score(
    bookmaker_weight: int,
):
    if bookmaker_weight >= 100:
        return 30

    if bookmaker_weight >= 90:
        return 25

    if bookmaker_weight >= 80:
        return 20

    if bookmaker_weight >= 70:
        return 15

    return 5


def calculate_market_score(
    movement: str,
):
    if movement == "ODDS_DROP":
        return 10

    if movement == "ODDS_UP":
        return 5

    return 0


def calculate_sharp_score(
    delta_percent: float,
    movement: str,
    velocity: str,
    bookmaker_weight: int,
):
    score = 0

    score += calculate_delta_score(
        delta_percent,
    )

    score += calculate_velocity_score(
        velocity,
    )

    score += calculate_bookmaker_score(
        bookmaker_weight,
    )

    score += calculate_market_score(
        movement,
    )

    return min(
        score,
        100,
    )