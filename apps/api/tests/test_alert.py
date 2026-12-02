from datetime import datetime

from database.init_db import init_database
from database.session import SessionLocal
from database.models import Alert


def test_create_alert():

    init_database()

    db = SessionLocal()

    alert = Alert(
        alert_type="test",
        severity="low",
        message="test alert",
        created_at=datetime.utcnow(),
        metadata_json={
            "source": "test"
        }
    )

    db.add(alert)
    db.commit()

    assert alert.id is not None

    db.close()
