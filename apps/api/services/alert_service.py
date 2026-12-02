from datetime import datetime

from sqlalchemy.orm import Session

from database.models import Alert


def create_alert(
    db: Session,
    data: dict
):

    alert = Alert(
        alert_type=data["alert_type"],
        severity=data["severity"],
        message=data["message"],
        created_at=datetime.utcnow(),
        metadata_json={}
    )

    db.add(alert)
    db.commit()
    db.refresh(alert)

    return alert
