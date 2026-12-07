from sqlalchemy.orm import Session

from ..models import MarketStateHistory


def get_previous_market_state(
    db: Session,
    *,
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
        return "INITIAL"

    if previous_state == current_state:
        return "NO_CHANGE"

    return f"{previous_state}_TO_{current_state}"


def save_market_state(
    db: Session,
    *,
    match_id: int,
    market: str,
    selection: str,
    state: str,
):
    previous = get_previous_market_state(
        db,
        match_id=match_id,
        market=market,
        selection=selection,
    )

    transition = detect_state_transition(
        previous.state if previous else None,
        state,
    )

    print(
        "[MARKET_STATE]",
        match_id,
        market,
        selection,
        previous.state if previous else None,
        "->",
        state,
        transition,
    )

    row = MarketStateHistory(
        match_id=match_id,
        market=market,
        selection=selection,
        state=state,
    )

    db.add(row)
    db.flush()

    return {
        "row": row,
        "transition": transition,
    }