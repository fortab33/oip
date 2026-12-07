from dataclasses import dataclass


@dataclass
class MarketEvent:

    event_type: str

    market: str

    selection: str

    previous_odds: float

    current_odds: float

    change_percent: float

    confidence: float

    reason: str

    strength: str

    velocity: str

    sharp_score: float



def detect_market_event(
    history,
    previous_history,
    market_state,
    confidence,
):

    if previous_history is None:
        return None


    previous_odds = history.previous_odds

    current_odds = history.current_odds

    change_percent = history.delta_percent


    strength = (
        history.strength
        or "UNKNOWN"
    )

    velocity = (
        history.velocity
        or "UNKNOWN"
    )

    sharp_score = (
        history.sharp_score
        or 0
    )


    print(
        "[ODDS_CHANGE]",
        previous_odds,
        "->",
        current_odds,
        change_percent,
        "%"
    )


    #
    # STEAM MOVE
    #
    if change_percent <= -12:

        return MarketEvent(
            event_type="STEAM_MOVE",
            market=history.market,
            selection=history.selection,
            previous_odds=previous_odds,
            current_odds=current_odds,
            change_percent=change_percent,
            confidence=confidence,
            reason="Strong odds drop",
            strength=strength,
            velocity=velocity,
            sharp_score=sharp_score,
        )


    #
    # ODDS DROP
    #
    if change_percent <= -5:

        return MarketEvent(
            event_type="ODDS_DROP",
            market=history.market,
            selection=history.selection,
            previous_odds=previous_odds,
            current_odds=current_odds,
            change_percent=change_percent,
            confidence=confidence,
            reason="Odds decreased",
            strength=strength,
            velocity=velocity,
            sharp_score=sharp_score,
        )


    #
    # ODDS RISE
    #
    if change_percent >= 5:

        return MarketEvent(
            event_type="ODDS_RISE",
            market=history.market,
            selection=history.selection,
            previous_odds=previous_odds,
            current_odds=current_odds,
            change_percent=change_percent,
            confidence=confidence,
            reason="Odds increased",
            strength=strength,
            velocity=velocity,
            sharp_score=sharp_score,
        )


    #
    # MARKET STATE CHANGE
    #
    if market_state in (
        "STEAM",
        "REVERSAL",
    ):

        return MarketEvent(
            event_type=market_state,
            market=history.market,
            selection=history.selection,
            previous_odds=previous_odds,
            current_odds=current_odds,
            change_percent=change_percent,
            confidence=confidence,
            reason="Market state transition",
            strength=strength,
            velocity=velocity,
            sharp_score=sharp_score,
        )


    return None