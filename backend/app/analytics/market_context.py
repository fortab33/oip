from dataclasses import dataclass
from datetime import timedelta

from sqlalchemy.orm import Session

from ..models import OddsHistory
from .bookmaker_leader import bookmaker_leader
from .market_consensus import consensus
from .market_momentum import momentum
from .market_statistics import statistics
from .state_confidence import calculate_state_confidence
from .cross_market import (
    build_cross_market_context,
    calculate_cross_market_confirmation,
)
from ..services.market_state_service import save_market_state
from ..services.market_event_service import process_market_event


MARKET_CONTEXT_WINDOW_MINUTES = 30


@dataclass
class MarketContext:

    history: OddsHistory

    previous_history: OddsHistory | None

    recent_histories: list[OddsHistory]

    statistics: dict

    momentum: dict

    consensus: dict

    bookmaker_leader: dict

    cross_market: list[dict]

    cross_market_confirmation: dict

    market_state: str

    state_confidence: float

    event_confidence: float



def get_previous_history(
    db: Session,
    history: OddsHistory,
):

    return (
        db.query(OddsHistory)
        .filter(
            OddsHistory.odds_id == history.odds_id,
            OddsHistory.id < history.id,
        )
        .order_by(
            OddsHistory.id.desc()
        )
        .first()
    )



def get_recent_histories(
    db: Session,
    history: OddsHistory,
):

    since = history.captured_at - timedelta(
        minutes=MARKET_CONTEXT_WINDOW_MINUTES
    )

    return (
        db.query(OddsHistory)
        .filter(
            OddsHistory.odds_id == history.odds_id,
            OddsHistory.captured_at >= since,
            OddsHistory.captured_at <= history.captured_at,
        )
        .order_by(
            OddsHistory.captured_at.asc()
        )
        .all()
    )



def get_previous_state(
    db: Session,
    history: OddsHistory,
):

    from ..models import MarketStateHistory

    return (
        db.query(MarketStateHistory)
        .filter(
            MarketStateHistory.match_id == history.match_id,
            MarketStateHistory.bookmaker_id == history.bookmaker_id,
            MarketStateHistory.market == history.market,
            MarketStateHistory.selection == history.selection,
        )
        .order_by(
            MarketStateHistory.id.desc()
        )
        .first()
    )



def calculate_market_state(
    statistics_data: dict,
    momentum_data: dict,
    consensus_data: dict,
    previous_state: str | None = None,
):

    momentum_state = momentum_data.get(
        "state",
        "NORMAL",
    )

    momentum_score = abs(
        momentum_data.get(
            "momentum_score",
            0,
        )
    )

    direction = momentum_data.get(
        "direction",
        "FLAT",
    )

    volatility = statistics_data.get(
        "volatility_score",
        0,
    )


    #
    # REVERSAL tylko po wcześniejszym STEAM
    #
    if (
        momentum_data.get("reversal")
        and previous_state == "STEAM"
    ):
        return "REVERSAL"



    #
    # główny sygnał momentum
    #
    if momentum_state == "STEAM":

        if momentum_score >= 80:
            return "STEAM"



    if momentum_state == "ACTIVE":

        return "ACTIVE"



    #
    # wysoka zmienność
    #
    if volatility >= 65:
        return "VOLATILE"



    #
    # brak zgody rynku
    #
    if (
        consensus_data.get(
            "consensus_percent",
            0,
        )
        < 50
    ):
        return "SPLIT"



    return "NORMAL"



def build_market_context(
    db: Session,
    history: OddsHistory,
):

    print(
        "[MARKET_CONTEXT]",
        history.id,
        history.market,
        history.selection,
    )


    previous_history = get_previous_history(
        db,
        history,
    )


    recent_histories = get_recent_histories(
        db,
        history,
    )


    statistics_data = statistics(
        recent_histories
    )


    momentum_data = momentum(
        recent_histories
    )

    print(
      "[MOMENTUM_DEBUG]",
      momentum_data,
    )

  
    consensus_data = consensus(
        recent_histories
    )


    leader_data = bookmaker_leader(
        recent_histories
    )


    cross_market_data = build_cross_market_context(
        db,
        history,
    )


    cross_market_confirmation = calculate_cross_market_confirmation(
        cross_market_data,
    )


    previous_state_row = get_previous_state(
        db,
        history,
    )


    previous_state = (
        previous_state_row.state
        if previous_state_row
        else None
    )


    previous_confidence = (
        previous_state_row.confidence
        if previous_state_row
        else 0
    )


    market_state = calculate_market_state(
        statistics_data,
        momentum_data,
        consensus_data,
        previous_state,
    )

    state_confidence = calculate_state_confidence(
        market_state,
        momentum_data,
        statistics_data,
        consensus_data,
        cross_market_confirmation,
    )


    cross_confidence = (
        cross_market_confirmation.get(
            "confidence",
            0,
        )
    )


    event_confidence = round(
        (
            state_confidence * 0.5
            +
            cross_confidence * 0.5
        ),
        2,
    )


    print(
        "[STATE_CONFIDENCE]",
        market_state,
        state_confidence,
        "EVENT_CONFIDENCE",
        event_confidence,
        "PREV",
        previous_state,
    )


    print(
        "[CROSS_MARKET]",
        cross_market_confirmation,
    )


    save_market_state(
        db,
        match_id=history.match_id,
        bookmaker_id=history.bookmaker_id,
        market=history.market,
        selection=history.selection,
        line=getattr(
            history,
            "line",
            None,
        ),
        state=market_state,
        confidence=state_confidence,
        source="MARKET_CONTEXT",
    )


    context = MarketContext(
        history=history,
        previous_history=previous_history,
        recent_histories=recent_histories,
        statistics=statistics_data,
        momentum=momentum_data,
        consensus=consensus_data,
        bookmaker_leader=leader_data,
        cross_market=cross_market_data,
        cross_market_confirmation=cross_market_confirmation,
        market_state=market_state,
        state_confidence=state_confidence,
        event_confidence=event_confidence,
    )


    process_market_event(
        db,
        history,
        context,
    )


    return context



def detect_market_transition(
    previous_state,
    current_state,
):

    if previous_state == "STEAM" and current_state == "REVERSAL":
        return "STEAM_TO_REVERSAL"


    if previous_state == "NORMAL" and current_state == "STEAM":
        return "NORMAL_TO_STEAM"


    if previous_state == "ACTIVE" and current_state == "STEAM":
        return "ACTIVE_TO_STEAM"


    if previous_state == "REVERSAL" and current_state == "STEAM":
        return "REVERSAL_TO_STEAM"


    return current_state