from database.session import SessionLocal

from services.event_service import create_event
from collectors.demo.collector import DemoCollector


def run_demo_collector():

    db = SessionLocal()

    collector = DemoCollector()

    result = collector.collect()

    event = create_event(
        db,
        event_type="collector_event",
        source=result["source"],
        data=result["data"]
    )

    db.close()

    return event
