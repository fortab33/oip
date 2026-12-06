from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...models import Observation
from ...schemas import (
    ObservationCreate,
    ObservationResponse,
)
from ...services.observation_service import create_observation


router = APIRouter(
    prefix="/observations",
    tags=["Observations"],
)




@router.post(
    "",
    response_model=ObservationResponse,
)
def create_observation_endpoint(
    payload: ObservationCreate,
    db: Session = Depends(get_db),
):
    return create_observation(
        db,
        source=payload.source,
        field=payload.field,
        value=payload.value,
        status=payload.status,
        metadata_json=payload.metadata_json,
    )


@router.get(
    "",
    response_model=list[ObservationResponse],
)
def get_observations(
    db: Session = Depends(get_db),
):
    return (
        db.query(Observation)
        .order_by(Observation.created_at.desc())
        .all()
    )