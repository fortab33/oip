from datetime import datetime

from sqlalchemy.orm import Session

from ..models import (
    OddsHistory,
    MarketStateHistory,
)


def get_odds_history(
    db: Session,
    *,
    match_id: int | None = None,
    bookmaker_id: int | None = None,
    market: str | None = None,
    selection: str | None = None,
    line: float | None = None,
    period: str | None = None,
    from_time: datetime | None = None,
    to_time: datetime | None = None,
    limit: int | None = None,
):

    query = db.query(OddsHistory)

    if match_id is not None:
        query = query.filter(
            OddsHistory.match_id == match_id,
        )

    if bookmaker_id is not None:
        query = query.filter(
            OddsHistory.bookmaker_id == bookmaker_id,
        )

    if market is not None:
        query = query.filter(
            OddsHistory.market == market,
        )

    if selection is not None:
        query = query.filter(
            OddsHistory.selection == selection,
        )

    if line is not None:
        query = query.filter(
            OddsHistory.line == line,
        )

    if period is not None:
        query = query.filter(
            OddsHistory.period == period,
        )

    if from_time is not None:
        query = query.filter(
            OddsHistory.captured_at >= from_time,
        )

    if to_time is not None:
        query = query.filter(
            OddsHistory.captured_at <= to_time,
        )

    query = query.order_by(
        OddsHistory.captured_at.asc(),
    )

    if limit is not None:
        query = query.limit(limit)

    return query.all()


def get_bookmaker_history(
    db: Session,
    *,
    bookmaker_id: int,
    limit: int | None = None,
):

    return get_odds_history(
        db,
        bookmaker_id=bookmaker_id,
        limit=limit,
    )


def get_match_history(
    db: Session,
    *,
    match_id: int,
    limit: int | None = None,
):

    return get_odds_history(
        db,
        match_id=match_id,
        limit=limit,
    )


def get_market_history(
    db: Session,
    *,
    match_id: int,
    market: str,
    selection: str | None = None,
    line: float | None = None,
    period: str | None = None,
    limit: int | None = None,
):

    return get_odds_history(
        db,
        match_id=match_id,
        market=market,
        selection=selection,
        line=line,
        period=period,
        limit=limit,
    )


def get_market_state_history(
    db: Session,
    *,
    match_id: int,
    market: str | None = None,
    selection: str | None = None,
    limit: int | None = None,
):

    query = db.query(
        MarketStateHistory
    ).filter(
        MarketStateHistory.match_id == match_id,
    )

    if market is not None:
        query = query.filter(
            MarketStateHistory.market == market,
        )

    if selection is not None:
        query = query.filter(
            MarketStateHistory.selection == selection,
        )

    query = query.order_by(
        MarketStateHistory.created_at.asc(),
    )

    if limit is not None:
        query = query.limit(limit)

    return query.all()