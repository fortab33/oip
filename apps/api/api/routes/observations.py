from fastapi import APIRouter, Depends, HTTPException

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


@router.get(
    "/{observation_id}",
    response_model=ObservationSchema
)
def get_observation(
    observation_id: int,
    db: Session = Depends(get_db)
):

    observation = db.query(
        Observation
    ).filter(
        Observation.id == observation_id
    ).first()


    if observation is None:

        raise HTTPException(
            status_code=404,
            detail="Observation not found"
        )


    return observation
