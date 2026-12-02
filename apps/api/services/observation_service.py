from sqlalchemy.orm import Session

from database.models import Observation


def create_observation(
    db: Session,
    data: dict
):

    observation = Observation(
        source=data["source"],
        field=data["field"],
        value=data["value"],
        observed_at=data["observed_at"],
        metadata_json=data["metadata"]
    )

    db.add(observation)
    db.commit()
    db.refresh(observation)

    return observation
