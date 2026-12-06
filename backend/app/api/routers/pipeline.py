from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...schemas import ObservationResponse
from ...services.pipeline_runner import run_demo_pipeline


router = APIRouter(
    prefix="/pipeline",
    tags=["Pipeline"],
)


@router.post(
    "/run",
    response_model=list[ObservationResponse],
)
def run_pipeline(
    db: Session = Depends(get_db),
):
    return run_demo_pipeline(db)