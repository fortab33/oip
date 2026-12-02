from jobs.base import JobBase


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

        for job in self.jobs:

            result = job.run()

            results.append(
                result
            )

        return results


runner = JobRunner()
