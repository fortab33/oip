from sqlalchemy.orm import Session

from ..collectors.demo_collector import DemoCollector
from .normalizer import normalize
from .observation_service import create_observation


def run_demo_pipeline(
    db: Session,
):

    collector = DemoCollector()

    result = collector.collect()

    observations = normalize(
        result["source"],
        result["data"],
    )

    saved = []

    for item in observations:

        observation = create_observation(
            db,
            source=item["source"],
            field=item["field"],
            value=item["value"],
            status=item["status"],
            metadata_json=item["metadata_json"],
        )

        saved.append(observation)

    return saved