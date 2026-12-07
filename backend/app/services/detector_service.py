from sqlalchemy.orm import Session

from ..analytics.market_context import build_market_context
from ..detectors.registry import DETECTORS
from ..models import OddsHistory
from ..services.event_service import create_event
from ..services.signal_service import create_signal
from ..services.market_state_service import detect_market_state


def create_signal_from_result(
    db: Session,
    result: dict,
):
    return create_signal(
        db=db,
        signal_type=result["signal_type"],
        source=result["source"],
        importance=result["importance"],
        confidence=result["confidence"],
        reason=result["reason"],
        payload=result["payload"],
    )


def build_state_payload(
    history: OddsHistory,
):
    if (
        history.previous_odds is None
        or history.current_odds is None
    ):
        return {}

    seconds = 0

    if history.captured_at:
        seconds = 1

    return detect_market_state(
        old_odds=history.previous_odds,
        new_odds=history.current_odds,
        seconds=seconds,
        previous_state=getattr(
            history,
            "market_state",
            None,
        ),
    )


def process_odds_history(
    db: Session,
    history: OddsHistory,
):
    signals = []

    state_payload = build_state_payload(
        history,
    )


    if history.movement != "STABLE":

        create_event(
            db=db,
            event_type=history.movement,
            source=history.source,
            league_id=None,
            importance=50,
            confidence=90,
            payload={
                "history_id": history.id,
                "match_id": history.match_id,
                "bookmaker_id": history.bookmaker_id,
                "market": history.market,
                "selection": history.selection,
                "previous_odds": history.previous_odds,
                "current_odds": history.current_odds,
                "delta": history.delta,
                "delta_percent": history.delta_percent,
                "movement": history.movement,
                "strength": history.strength,
                "velocity": history.velocity,
                "bookmaker_weight": history.bookmaker_weight,
                "sharp_score": history.sharp_score,

                "market_state": state_payload,
            },
        )


    context = build_market_context(
        db,
        history,
    )


    for detector in DETECTORS:

        result = detector.detect(
            db,
            context,
        )

        if result is None:
            continue


        if "payload" not in result:
            result["payload"] = {}


        result["payload"].update(
            {
                "history_id": history.id,
                "sharp_score": history.sharp_score,
                "velocity": history.velocity,
                "bookmaker_weight": history.bookmaker_weight,
                "movement": history.movement,
                "delta_percent": history.delta_percent,

                "market_state": state_payload,

                "context_state": context.market_state,
            }
        )


        signal = create_signal_from_result(
            db,
            result,
        )

        signals.append(
            signal,
        )


    return signals