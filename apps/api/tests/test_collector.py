from database.init_db import init_database
from collectors.runner import run_demo_collector


def test_demo_collector_flow():

    init_database()

    event = run_demo_collector()

    assert event.id is not None
    assert event.source == "demo"
