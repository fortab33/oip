from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...models import Odds
from ...schemas import ObservationResponse
from ...services.pipeline_runner import run_demo_pipeline
from ...services.history_service import create_odds_history
from ...services.test_seed import create_test_data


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


@router.post(
    "/create-test-data",
)
def create_test_data_endpoint(
    db: Session = Depends(get_db),
):
    odds = create_test_data(db)

    return {
        "status": "ok",
        "odds_id": odds.id,
        "value": odds.odds,
    }


@router.post(
    "/test-odds-drop",
)
def test_odds_drop(
    db: Session = Depends(get_db),
):
    odds = db.query(Odds).first()

    if not odds:
        return {
            "status": "error",
            "message": "No odds record found",
        }

    history = create_odds_history(
        db=db,
        odds=odds,
        new_value=round(
            odds.odds * 0.90,
            2,
        ),
        source="test",
    )

    return {
        "status": "ok",
        "history_id": history.id,
        "previous": history.previous_odds,
        "current": history.current_odds,
        "delta_percent": history.delta_percent,
    }