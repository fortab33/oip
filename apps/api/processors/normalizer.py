from datetime import datetime


def normalize(
    source: str,
    data: dict
):

    observations = []

    for key, value in data.items():

        observations.append(
            {
                "source": source,
                "field": key,
                "value": str(value),
                "observed_at": datetime.utcnow(),
                "metadata": {}
            }
        )

    return observations
