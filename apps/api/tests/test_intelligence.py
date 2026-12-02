from datetime import datetime

from database.init_db import init_database
from database.session import SessionLocal

from database.models import Observation

from rules.pipeline import analyze_observation


def test_intelligence_pipeline():

    init_database()

    db = SessionLocal()

    observation = Observation(
        source="demo",
        field="message",
        value="demo event",
        observed_at=datetime.utcnow(),
        metadata_json={}
    )

    db.add(observation)
    db.commit()
    db.refresh(observation)

    alerts = analyze_observation(
        observation
    )

    assert len(alerts) > 0

    alert = alerts[0]

    assert alert.alert_type == "demo"
    assert alert.severity == "low"

    db.close()
