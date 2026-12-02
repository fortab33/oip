from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from database.session import SessionLocal
from database.models import Observation

from api.schemas.observation import ObservationSchema


router = APIRouter(
    prefix="/observations",
    tags=["observations"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get(
    "/",
    response_model=list[ObservationSchema]
)
def get_observations(
    db: Session = Depends(get_db)
):

    return db.query(
        Observation
    ).all()
