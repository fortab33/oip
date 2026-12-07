from sqlalchemy.orm import Session

from ..models import MarketStateHistory


def save_market_state(
    db: Session,
    *,
    match_id: int,
    bookmaker_id: int,
    market: str,
    selection: str,
    line: float | None = None,
    state: str,
    confidence: float = 0,
    source: str = "detector",
):

    history = MarketStateHistory(
        match_id=match_id,
        bookmaker_id=bookmaker_id,
        market=market,
        selection=selection,
        line=line,
        state=state,
        confidence=confidence,
        source=source,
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
            MarketStateHistory.id.desc()
        )
        .first()
    )



def detect_state_transition(
    previous_state: str | None,
    current_state: str,
):

    if previous_state is None:
        return None

    if previous_state == current_state:
        return None

    return f"{previous_state}_TO_{current_state}"



def detect_market_state(
    old_odds: float,
    new_odds: float,
    delta: float,
    delta_percent: float,
    movement: str,
    seconds: float | None = None,
    velocity=None,
    bookmaker_weight=None,
    sharp_score=None,
):

    if delta_percent <= -10:
        return "STEAM"

    if delta_percent <= -5:
        return "ACTIVE"

    if delta_percent >= 5:
        return "REVERSAL"

    if movement != "STABLE":
        return "ACTIVE"

    return "NORMAL"