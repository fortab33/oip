from database.init_db import init_database

from processors.pipeline import run_pipeline


def test_observation_pipeline():

    init_database()

    observations = run_pipeline()

    assert len(observations) > 0

    observation = observations[0]

    assert observation.source == "demo"
    assert observation.field == "message"
    assert observation.value == "demo event"
