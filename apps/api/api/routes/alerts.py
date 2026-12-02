from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from database.session import SessionLocal
from database.models import Alert

from api.schemas.alert import AlertSchema


router = APIRouter(
    prefix="/alerts",
    tags=["alerts"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get(
    "/",
    response_model=list[AlertSchema]
)
def get_alerts(
    db: Session = Depends(get_db)
):

    return db.query(
        Alert
    ).all()


@router.get(
    "/{alert_id}",
    response_model=AlertSchema
)
def get_alert(
    alert_id: int,
    db: Session = Depends(get_db)
):

    alert = db.query(
        Alert
    ).filter(
        Alert.id == alert_id
    ).first()


    if alert is None:

        raise HTTPException(
            status_code=404,
            detail="Alert not found"
        )


    return alert
