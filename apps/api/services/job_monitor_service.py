from datetime import datetime

from database.models import JobExecution


def start_execution(
    db,
    job_name
):

    execution = JobExecution(
        job_name=job_name,
        status="running",
        started_at=datetime.utcnow()
    )

    db.add(execution)
    db.commit()
    db.refresh(execution)

    return execution


def finish_execution(
    db,
    execution,
    result
):

    execution.status = "success"
    execution.finished_at = datetime.utcnow()
    execution.result_json = result

    db.commit()

    return execution
