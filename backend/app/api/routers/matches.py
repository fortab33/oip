from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...schemas import (
    MatchCreate,
    MatchResponse,
)
from ...services.match_service import (
    create_match,
    get_matches,
)


router = APIRouter(
    prefix="/matches",
    tags=["Matches"],
)


@router.post(
    "",
    response_model=MatchResponse,
)
def create_match_endpoint(
    payload: MatchCreate,
    db: Session = Depends(get_db),
):
    return create_match(
        db,
        league_id=payload.league_id,
        home_team=payload.home_team,
        away_team=payload.away_team,
        start_time=payload.start_time,
        status=payload.status,
    )


@router.get(
    "",
    response_model=list[MatchResponse],
)
def get_matches_endpoint(
    db: Session = Depends(get_db),
):
    return get_matches(db)