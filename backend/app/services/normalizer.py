from datetime import datetime


def normalize(
    source: str,
    data: dict,
):
    observations = []

    for field, value in data.items():

        observations.append(
            {
                "source": source,
                "field": field,
                "value": str(value),
                "status": "recorded",
                "metadata_json": {
                    "normalized_at": datetime.utcnow().isoformat()
                },
            }
        )

    return observations