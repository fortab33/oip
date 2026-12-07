STATE_WEIGHTS = {
    "STEAM": 90,
    "ACTIVE": 55,
    "VOLATILE": 45,
    "REVERSAL": 90,
    "SPLIT": 35,
    "NORMAL": 10,
}


def calculate_state_confidence(
    *,
    state: str,
    momentum: dict,
    statistics: dict,
    consensus: dict,
    bookmaker_leader: dict,
    previous_state: str | None = None,
    previous_confidence: float = 0,
):
    score = 0

    # baza aktualnego stanu
    score += STATE_WEIGHTS.get(
        state,
        20,
    )

    # momentum
    momentum_score = momentum.get(
        "momentum_score",
        0,
    )

    score += min(
        abs(momentum_score) * 0.15,
        15,
    )

    # stabilizacja poprzedniego silnego stanu
    if previous_state == state:
        score += 10

    # utrzymanie STEAM / REVERSAL
    if previous_state in (
        "STEAM",
        "REVERSAL",
    ):
        if state == previous_state:
            score += 15

        elif state == "ACTIVE":
            score -= 15

    # przejście STEAM -> REVERSAL
    if (
        previous_state == "STEAM"
        and state == "REVERSAL"
    ):
        score += 20

    # przejście REVERSAL -> STEAM
    if (
        previous_state == "REVERSAL"
        and state == "STEAM"
    ):
        score += 20

    # zmienność
    volatility = statistics.get(
        "volatility_score",
        0,
    )

    if state == "VOLATILE":
        score += min(
            volatility * 0.2,
            10,
        )

    # konsensus bookmakerów
    consensus_percent = consensus.get(
        "consensus_percent",
        0,
    )

    score += min(
        consensus_percent * 0.1,
        10,
    )

    # wpływ lidera
    bookmaker_weight = bookmaker_leader.get(
        "weight",
        0,
    )

    score += min(
        bookmaker_weight * 0.05,
        10,
    )

    # bez gwałtownych skoków w dół
    if previous_confidence:
        if previous_confidence > 80:
            score = max(
                score,
                70,
            )

    return round(
        min(
            max(score, 0),
            100,
        ),
        2,
    )


def is_strong_state(
    confidence: float,
    threshold: float = 70,
):
    return confidence >= threshold


def compare_state_confidence(
    previous_confidence: float,
    current_confidence: float,
):
    difference = (
        current_confidence
        - previous_confidence
    )

    if difference >= 20:
        return "STRENGTHENING"

    if difference <= -20:
        return "WEAKENING"

    return "STABLE"