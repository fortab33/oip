from database.session import SessionLocal

from jobs.base import JobBase
from services.job_monitor_service import (
    start_execution,
    finish_execution
)


class JobRunner:

    def __init__(self):
        self.jobs = []

    def register(
        self,
        job: JobBase
    ):
        self.jobs.append(
            job
        )

    def run_all(self):

        results = []

        db = SessionLocal()

        for job in self.jobs:

            execution = start_execution(
                db,
                job.name
            )

            try:

                result = job.run()

                finish_execution(
                    db,
                    execution,
                    result
                )

                results.append(
                    result
                )

            except Exception as error:

                execution.status = "failed"
                execution.result_json = {
                    "error": str(error)
                }

                db.commit()

        db.close()

        return results


runner = JobRunner()
