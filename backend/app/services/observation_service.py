from sqlalchemy.orm import Session

from ..models import Observation
from .event_service import create_event
from .rule_service import evaluate_and_create_signals


def create_observation(
    db: Session,
    *,
    source: str,
    field: str,
    value: str,
    status: str = "recorded",
    metadata_json: dict | None = None,
) -> Observation:

    observation = Observation(
        source=source,
        field=field,
        value=value,
        status=status,
        metadata_json=metadata_json or {},
    )

    db.add(observation)
    db.commit()
    db.refresh(observation)


    create_event(
        db,
        event_type="observation.created",
        source=source,
        importance=10,
        confidence=100,
        payload={
            "observation_id": observation.id,
            "field": field,
            "value": value,
        },
    )


    evaluate_and_create_signals(
        db,
        observation,
    )


    return observation