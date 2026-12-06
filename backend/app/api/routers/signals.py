from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ...models import Signal
from ...schemas import SignalResponse


router = APIRouter(
    prefix="/signals",
    tags=["Signals"],
)




@router.get(
    "",
    response_model=list[SignalResponse],
)
def get_signals(
    db: Session = Depends(get_db),
):
    return (
        db.query(Signal)
        .order_by(Signal.created_at.desc())
        .all()
    )