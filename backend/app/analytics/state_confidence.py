def calculate_state_confidence(
    market_state: str,
    momentum_data: dict,
    statistics_data: dict,
    consensus_data: dict,
    cross_market_confirmation: dict,
):
    confidence = 20.0

    confidence += min(
        abs(momentum_data.get("momentum_score", 0)) * 0.4,
        40,
    )

    confidence += min(
        statistics_data.get("volatility_score", 0) * 0.2,
        15,
    )

    confidence += min(
        consensus_data.get("consensus_percent", 0) * 0.15,
        15,
    )

    confidence += min(
        cross_market_confirmation.get("confidence", 0) * 0.1,
        10,
    )

    if market_state == "STEAM":
        confidence += 10

    elif market_state == "REVERSAL":
        confidence += 8

    elif market_state == "ACTIVE":
        confidence += 5

    return round(
        min(confidence, 100),
        2,
    )