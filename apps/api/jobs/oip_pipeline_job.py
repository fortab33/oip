from jobs.base import JobBase

from collectors.demo.collector import DemoCollector
from processors.normalizer import normalize

from services.observation_service import create_observation
from rules.pipeline import analyze_observation

from database.session import SessionLocal


class OIPPipelineJob(JobBase):

    name = "oip_pipeline"

    def run(self):

        db = SessionLocal()

        collector = DemoCollector()

        data = collector.collect()

        observations = normalize(
            data["source"],
            data["data"]
        )

        alerts_count = 0

        for item in observations:

            observation = create_observation(
                db,
                item
            )

            alerts = analyze_observation(
                observation
            )

            alerts_count += len(
                alerts
            )

        db.close()

        return {
            "status": "success",
            "observations": len(observations),
            "alerts": alerts_count
        }
