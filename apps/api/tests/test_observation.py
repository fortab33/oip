from datetime import datetime

from database.init_db import init_database
from database.session import SessionLocal
from database.models import Observation


def test_create_observation():

    init_database()

    db = SessionLocal()

    observation = Observation(
        source="demo",
        field="message",
        value="hello",
        observed_at=datetime.utcnow(),
        metadata={
            "type": "test"
        }
    )

    db.add(observation)
    db.commit()

    assert observation.id is not None

    db.close()
