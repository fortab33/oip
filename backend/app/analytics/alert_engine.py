from sqlalchemy.orm import Session

from ..models import Alert
from .market_context import detect_market_transition


def create_market_alert(
    db: Session,
    history,
    previous_state,
    current_state,
    confidence,
    cross_market_confirmation=None,
):

    transition = detect_market_transition(
        previous_state,
        current_state,
    )


    if transition == current_state:
        return None


    title = None
    importance = 50


    if transition == "NORMAL_TO_STEAM":

        title = "STEAM MOVE DETECTED"
        importance = 90


    elif transition == "ACTIVE_TO_STEAM":

        title = "STRONG STEAM CONFIRMATION"
        importance = 95


    elif transition == "STEAM_TO_REVERSAL":

        title = "STEAM REVERSAL"
        importance = 90


    else:

        title = transition



    alert = Alert(
        match_id=history.match_id,
        market=history.market,
        selection=history.selection,
        title=title,
        message=(
            f"{history.market} "
            f"{history.selection}: "
            f"{previous_state} -> {current_state}"
        ),
        importance=importance,
        confidence=confidence,
        status="NEW",
    )


    db.add(alert)

    db.commit()

    db.refresh(alert)


    print(
        "[ALERT_CREATED]",
        title,
        confidence,
    )


    return alert