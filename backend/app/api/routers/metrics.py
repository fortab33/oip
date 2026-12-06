from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...models import RuleMetric
from ...schemas import RuleMetricResponse


router = APIRouter(
    prefix="/metrics",
    tags=["Metrics"],
)




@router.get(
    "/rules",
    response_model=list[RuleMetricResponse],
)
def get_rule_metrics(
    db: Session = Depends(get_db),
):
    return (
        db.query(RuleMetric)
        .order_by(RuleMetric.created_at.desc())
        .all()
    )