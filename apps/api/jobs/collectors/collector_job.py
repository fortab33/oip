from jobs.base import JobBase

from collectors.runner import run_demo_collector


class CollectorJob(JobBase):

    name = "collector_job"

    def run(self):

        event = run_demo_collector()

        return {
            "status": "success",
            "event_id": event.id
        }
