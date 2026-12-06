from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...schemas import (
    LeagueCreate,
    LeagueResponse,
)

from ...services.league_service import (
    create_league,
    get_leagues,
)


router = APIRouter(
    prefix="/leagues",
    tags=["Leagues"],
)


@router.post(
    "",
    response_model=LeagueResponse,
)
def create_league_endpoint(
    payload: LeagueCreate,
    db: Session = Depends(get_db),
):
    return create_league(
        db,
        sport_id=payload.sport_id,
        name=payload.name,
        slug=payload.slug,
    )


@router.get(
    "",
    response_model=list[LeagueResponse],
)
def get_leagues_endpoint(
    db: Session = Depends(get_db),
):
    return get_leagues(db)