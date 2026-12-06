from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...schemas import (
    BookmakerCreate,
    BookmakerUpdate,
    BookmakerResponse,
)
from ...services.bookmaker_service import (
    create_bookmaker,
    delete_bookmaker,
    get_bookmaker,
    get_bookmakers,
    update_bookmaker,
)

router = APIRouter(
    prefix="/bookmakers",
    tags=["Bookmakers"],
)


@router.post(
    "",
    response_model=BookmakerResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_bookmaker_endpoint(
    payload: BookmakerCreate,
    db: Session = Depends(get_db),
):
    return create_bookmaker(
        db,
        name=payload.name,
        country=payload.country,
        website=payload.website,
        active=payload.active,
    )


@router.get(
    "",
    response_model=list[BookmakerResponse],
)
def list_bookmakers(
    db: Session = Depends(get_db),
):
    return get_bookmakers(db)


@router.get(
    "/{bookmaker_id}",
    response_model=BookmakerResponse,
)
def get_bookmaker_endpoint(
    bookmaker_id: int,
    db: Session = Depends(get_db),
):
    bookmaker = get_bookmaker(db, bookmaker_id)

    if bookmaker is None:
        raise HTTPException(
            status_code=404,
            detail="Bookmaker not found",
        )

    return bookmaker


@router.put(
    "/{bookmaker_id}",
    response_model=BookmakerResponse,
)
def update_bookmaker_endpoint(
    bookmaker_id: int,
    payload: BookmakerUpdate,
    db: Session = Depends(get_db),
):
    bookmaker = get_bookmaker(db, bookmaker_id)

    if bookmaker is None:
        raise HTTPException(
            status_code=404,
            detail="Bookmaker not found",
        )

    return update_bookmaker(
        db,
        bookmaker,
        name=payload.name,
        country=payload.country,
        website=payload.website,
        active=payload.active,
    )


@router.delete(
    "/{bookmaker_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_bookmaker_endpoint(
    bookmaker_id: int,
    db: Session = Depends(get_db),
):
    bookmaker = get_bookmaker(db, bookmaker_id)

    if bookmaker is None:
        raise HTTPException(
            status_code=404,
            detail="Bookmaker not found",
        )

    delete_bookmaker(
        db,
        bookmaker,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)