from datetime import datetime

from database.models import Observation

from rules.register import register_rules
from rules.engine import engine


def test_demo_rule():

    register_rules()

    observation = Observation(
        source="demo",
        field="message",
        value="demo event",
        observed_at=datetime.utcnow(),
        metadata_json={}
    )

    results = engine.evaluate(
        observation
    )

    assert len(results) > 0

    assert results[0]["alert_type"] == "demo"
