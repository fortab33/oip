from database.session import SessionLocal

from collectors.demo.collector import DemoCollector
from processors.normalizer import normalize
from services.observation_service import create_observation


def run_pipeline():

    db = SessionLocal()

    collector = DemoCollector()

    result = collector.collect()

    observations = normalize(
        result["source"],
        result["data"]
    )

    saved = []

    for item in observations:

        observation = create_observation(
            db,
            item
        )

        saved.append(
            observation
        )

    db.close()

    return saved
