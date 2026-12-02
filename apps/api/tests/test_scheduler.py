from database.init_db import init_database

from scheduler.scheduler import scheduler
from jobs.collectors.collector_job import CollectorJob
from jobs.runner import runner


def test_scheduler():

    init_database()

    runner.register(
        CollectorJob()
    )

    result = scheduler.start()

    assert len(result) > 0
