from database.init_db import init_database

from jobs.oip_pipeline_job import OIPPipelineJob


def test_oip_pipeline():

    init_database()

    job = OIPPipelineJob()

    result = job.run()

    assert result["status"] == "success"
    assert result["observations"] > 0
