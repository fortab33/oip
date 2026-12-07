from datetime import datetime

from sqlalchemy.orm import Session

from ..models import Odds, OddsHistory
from .bookmaker_weight_service import get_bookmaker_weight
from .detector_service import process_odds_history
from ..scoring.sharp_score import calculate_sharp_score


def calculate_delta(
    old_odds: float,
    new_odds: float,
):
    return round(
        new_odds - old_odds,
        4,
    )


def calculate_delta_percent(
    old_odds: float,
    new_odds: float,
):
    if old_odds == 0:
        return 0

    return round(
        ((new_odds - old_odds) / old_odds) * 100,
        2,
    )


def detect_movement(
    old_odds: float,
    new_odds: float,
):
    if new_odds < old_odds:
        return "ODDS_DROP"

    if new_odds > old_odds:
        return "ODDS_UP"

    return "STABLE"


def detect_strength(
    delta_percent: float,
):
    value = abs(delta_percent)

    if value >= 10:
        return "STRONG"

    if value >= 5:
        return "MEDIUM"

    return "WEAK"


def detect_velocity(
    minutes: float | None,
):
    if minutes is None:
        return "UNKNOWN"

    if minutes <= 15:
        return "HIGH"

    if minutes <= 120:
        return "MEDIUM"

    return "LOW"


def get_last_history(
    db: Session,
    odds_id: int,
):
    return (
        db.query(OddsHistory)
        .filter(
            OddsHistory.odds_id == odds_id,
        )
        .order_by(
            OddsHistory.captured_at.desc(),
        )
        .first()
    )


def create_odds_history(
    db: Session,
    odds: Odds,
    new_value: float,
    source: str = "unknown",
):

    old_value = odds.odds

    print(
        "[CREATE_ODDS_HISTORY]",
        odds.id,
        odds.market,
        odds.selection,
        old_value,
        new_value,
    )
  
    delta = calculate_delta(
        old_value,
        new_value,
    )

    delta_percent = calculate_delta_percent(
        old_value,
        new_value,
    )

    movement = detect_movement(
        old_value,
        new_value,
    )

    strength = detect_strength(
        delta_percent,
    )

    last_history = get_last_history(
        db,
        odds.id,
    )

    velocity = "UNKNOWN"

    if last_history:
        seconds = (
            datetime.utcnow()
            - last_history.captured_at
        ).total_seconds()

        velocity = detect_velocity(
            seconds / 60,
        )

    bookmaker_weight = get_bookmaker_weight(
        odds.bookmaker.name,
    )

    sharp_score = calculate_sharp_score(
        delta_percent,
        movement,
        velocity,
        bookmaker_weight,
    )

    history = OddsHistory(
        odds_id=odds.id,
        match_id=odds.match_id,
        bookmaker_id=odds.bookmaker_id,
        market=odds.market,
        selection=odds.selection,
        previous_odds=old_value,
        current_odds=new_value,
        delta=delta,
        delta_percent=delta_percent,
        movement=movement,
        strength=strength,
        velocity=velocity,
        bookmaker_weight=bookmaker_weight,
        sharp_score=sharp_score,
        source=source,
    )

    db.add(history)

    db.flush()

    process_odds_history(
        db,
        history,
    )

    odds.odds = new_value

    db.commit()

    db.refresh(history)

    return history