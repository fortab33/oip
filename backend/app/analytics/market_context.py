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
            OddsHistory.match_id == history.match_id,
            OddsHistory.market == history.market,
            OddsHistory.selection == history.selection,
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

    momentum_score = momentum_data.get(
        "momentum_score",
        0,
    )

    volatility = statistics_data.get(
        "volatility_score",
        0,
    )

    direction = momentum_data.get(
        "direction",
        "FLAT",
    )

    if (
        momentum_score >= 85
        and direction != "FLAT"
    ):
        return "STEAM"

    if (
        previous_state == "STEAM"
        and direction != "FLAT"
    ):
        return "REVERSAL"

    if volatility >= 65:
        return "VOLATILE"

    if momentum_score >= 55:
        return "ACTIVE"

    if consensus_data.get(
        "consensus_percent",
        0,
    ) < 50:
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


    market_state = calculate_market_state(
        statistics_data,
        momentum_data,
        consensus_data,
        previous_state,
    )


    state_confidence = calculate_state_confidence(
        state=market_state,
        momentum=momentum_data,
        statistics=statistics_data,
        consensus=consensus_data,
        bookmaker_leader=leader_data,
    )


    print(
        "[STATE_CONFIDENCE]",
        market_state,
        state_confidence,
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
        market=history.market,
        selection=history.selection,
        state=market_state,
    )


    return MarketContext(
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
    )


def detect_market_transition(
    previous_state: str,
    current_state: str,
):

    if (
        previous_state == "STEAM"
        and current_state == "NORMAL"
    ):
        return "REVERSAL"

    if (
        previous_state == "STEAM"
        and current_state == "ACTIVE"
    ):
        return "PRESSURE"

    if (
        previous_state == "ACTIVE"
        and current_state == "NORMAL"
    ):
        return "STABLE"

    return current_state