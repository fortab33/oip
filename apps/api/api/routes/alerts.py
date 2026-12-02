from fastapi import APIRouter, Depends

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
