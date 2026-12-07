from sqlalchemy.orm import Session

from ..models import MarketStateHistory


def detect_market_state(
    old_odds: float,
    new_odds: float,
    delta: float,
    delta_percent: float,
    movement: str,
    seconds: float | None = None,
    velocity: float | None = None,
    bookmaker_weight: float | None = None,
    sharp_score: float | None = None,
):
    """
    Określa stan rynku na podstawie ruchu kursów.
    """

    if delta_percent <= -10:
        return "STEAM_MOVE"

    if delta_percent <= -5:
        return "ODDS_DROP"

    if delta_percent >= 5:
        return "ODDS_RISE"

    if velocity is not None and velocity > 0.05:
        return "FAST_MOVE"

    if movement != "STABLE":
        return "LINE_SHIFT"

    return "STABLE"



def save_market_state(
    db: Session,
    match_id: int,
    market: str,
    selection: str,
    state: str,
    old_odds: float,
    new_odds: float,
):
    history = MarketStateHistory(
        match_id=match_id,
        market=market,
        selection=selection,
        state=state,
        old_odds=old_odds,
        new_odds=new_odds,
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return history



def get_previous_market_state(
    db: Session,
    match_id: int,
    market: str,
    selection: str,
):
    return (
        db.query(MarketStateHistory)
        .filter(
            MarketStateHistory.match_id == match_id,
            MarketStateHistory.market == market,
            MarketStateHistory.selection == selection,
        )
        .order_by(
            MarketStateHistory.created_at.desc()
        )
        .first()
    )

def detect_state_transition(
    previous_state: str | None,
    current_state: str,
):
    """
    Wykrywa zmianę fazy rynku.
    """

    if previous_state is None:
        return None

    if previous_state == current_state:
        return None

    return {
        "from": previous_state,
        "to": current_state,
        "transition": f"{previous_state}_TO_{current_state}",
    }