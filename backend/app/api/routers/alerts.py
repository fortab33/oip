from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...models import Alert, AlertHistory
from ...schemas import (
    AlertHistoryResponse,
    AlertResponse,
)
from ...services.alert_service import (
    acknowledge_alert,
    resolve_alert,
)


router = APIRouter(
    prefix="/alerts",
    tags=["Alerts"],
)




@router.get(
    "",
    response_model=list[AlertResponse],
)
def get_alerts(
    db: Session = Depends(get_db),
):
    return (
        db.query(Alert)
        .order_by(Alert.created_at.desc())
        .all()
    )


@router.get(
    "/{alert_id}/history",
    response_model=list[AlertHistoryResponse],
)
def get_alert_history(
    alert_id: int,
    db: Session = Depends(get_db),
):
    return (
        db.query(AlertHistory)
        .filter(AlertHistory.alert_id == alert_id)
        .order_by(AlertHistory.created_at.asc())
        .all()
    )


@router.post(
    "/{alert_id}/ack",
    response_model=AlertResponse,
)
def acknowledge(
    alert_id: int,
    db: Session = Depends(get_db),
):
    return acknowledge_alert(
        db,
        alert_id,
    )


@router.post(
    "/{alert_id}/resolve",
    response_model=AlertResponse,
)
def resolve(
    alert_id: int,
    db: Session = Depends(get_db),
):
    return resolve_alert(
        db,
        alert_id,
    )