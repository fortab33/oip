from database.init_db import init_database
from database.session import SessionLocal

from jobs.runner import runner
from jobs.collectors.collector_job import CollectorJob

from database.models import JobExecution


def test_job_monitoring():

    init_database()

    runner.register(
        CollectorJob()
    )

    runner.run_all()

    db = SessionLocal()

    execution = db.query(
        JobExecution
    ).first()

    assert execution is not None
    assert execution.status == "success"

    db.close()
