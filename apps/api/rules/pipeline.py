from database.session import SessionLocal

from rules.engine import engine
from rules.register import register_rules

from services.alert_service import create_alert


def analyze_observation(
    observation
):

    db = SessionLocal()

    register_rules()

    results = engine.evaluate(
        observation
    )

    alerts = []

    for result in results:

        alert = create_alert(
            db,
            result
        )

        alerts.append(
            alert
        )

    db.close()

    return alerts
