from database.session import SessionLocal

from collectors.demo.collector import DemoCollector
from processors.normalizer import normalize
from services.observation_service import create_observation
from services.event_service import create_event


def run_pipeline():

    db = SessionLocal()

    try:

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

            saved.append(observation)

            create_event(
                db=db,
                event_type="observation.created",
                source=item["source"],
                observed_at=item["observed_at"],
                payload=item,
            )

        return saved

    finally:

        db.close()