from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...schemas import (
    SportCreate,
    SportUpdate,
    SportResponse,
)
from ...services.sport_service import (
    create_sport,
    delete_sport,
    get_sport,
    get_sports,
    update_sport,
)

router = APIRouter(
    prefix="/sports",
    tags=["Sports"],
)


@router.post(
    "",
    response_model=SportResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_sport_endpoint(
    payload: SportCreate,
    db: Session = Depends(get_db),
):
    return create_sport(
        db,
        name=payload.name,
        slug=payload.slug,
    )


@router.get(
    "",
    response_model=list[SportResponse],
)
def list_sports(
    db: Session = Depends(get_db),
):
    return get_sports(db)


@router.get(
    "/{sport_id}",
    response_model=SportResponse,
)
def get_sport_endpoint(
    sport_id: int,
    db: Session = Depends(get_db),
):
    sport = get_sport(
        db,
        sport_id,
    )

    if sport is None:
        raise HTTPException(
            status_code=404,
            detail="Sport not found",
        )

    return sport


@router.put(
    "/{sport_id}",
    response_model=SportResponse,
)
def update_sport_endpoint(
    sport_id: int,
    payload: SportUpdate,
    db: Session = Depends(get_db),
):
    sport = get_sport(
        db,
        sport_id,
    )

    if sport is None:
        raise HTTPException(
            status_code=404,
            detail="Sport not found",
        )

    return update_sport(
        db,
        sport,
        name=payload.name,
        slug=payload.slug,
    )


@router.delete(
    "/{sport_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_sport_endpoint(
    sport_id: int,
    db: Session = Depends(get_db),
):
    sport = get_sport(
        db,
        sport_id,
    )

    if sport is None:
        raise HTTPException(
            status_code=404,
            detail="Sport not found",
        )

    delete_sport(
        db,
        sport,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)