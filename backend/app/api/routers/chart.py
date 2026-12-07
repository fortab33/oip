from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ...database import get_db
from ...services.chart_query_service import get_chart_data


router = APIRouter(
    prefix="/history",
    tags=["Chart"],
)


@router.get("/chart")
def chart_history(
    match_id: int,
    market: str,
    selection: str | None = Query(default=None),
    line: float | None = Query(default=None),
    period: str = Query(default="FT"),
    bookmaker_ids: list[int] | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_chart_data(
        db=db,
        match_id=match_id,
        market=market,
        selection=selection,
        line=line,
        period=period,
        bookmaker_ids=bookmaker_ids,
    )