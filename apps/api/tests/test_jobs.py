from database.init_db import init_database

from jobs.collectors.collector_job import CollectorJob


def test_collector_job():

    init_database()

    job = CollectorJob()

    result = job.run()

    assert result["status"] == "success"
    assert result["event_id"] is not None
