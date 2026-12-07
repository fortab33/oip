from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ...database import get_db
from ...services.history_query_service import (
    get_bookmaker_history,
    get_market_history,
    get_match_history,
    get_odds_history,
    get_market_state_history,
)


router = APIRouter(
    prefix="/history",
    tags=["History"],
)


@router.get("/odds")
def odds_history(
    match_id: int | None = Query(default=None),
    bookmaker_id: int | None = Query(default=None),
    market: str | None = Query(default=None),
    selection: str | None = Query(default=None),
    line: float | None = Query(default=None),
    period: str | None = Query(default=None),
    from_time: datetime | None = Query(default=None),
    to_time: datetime | None = Query(default=None),
    limit: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_odds_history(
        db=db,
        match_id=match_id,
        bookmaker_id=bookmaker_id,
        market=market,
        selection=selection,
        line=line,
        period=period,
        from_time=from_time,
        to_time=to_time,
        limit=limit,
    )


@router.get("/match/{match_id}")
def match_history(
    match_id: int,
    limit: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_match_history(
        db=db,
        match_id=match_id,
        limit=limit,
    )


@router.get("/bookmaker/{bookmaker_id}")
def bookmaker_history(
    bookmaker_id: int,
    limit: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_bookmaker_history(
        db=db,
        bookmaker_id=bookmaker_id,
        limit=limit,
    )


@router.get("/market")
def market_history(
    match_id: int = Query(...),
    market: str = Query(...),
    selection: str | None = Query(default=None),
    line: float | None = Query(default=None),
    period: str | None = Query(default=None),
    limit: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_market_history(
        db=db,
        match_id=match_id,
        market=market,
        selection=selection,
        line=line,
        period=period,
        limit=limit,
    )


@router.get("/market-state/{match_id}")
def market_state_history(
    match_id: int,
    market: str | None = Query(default=None),
    selection: str | None = Query(default=None),
    limit: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_market_state_history(
        db=db,
        match_id=match_id,
        market=market,
        selection=selection,
        limit=limit,
    )