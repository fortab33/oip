from sqlalchemy.orm import Session

from .observation_service import create_observation


def process_observation(
    db: Session,
    *,
    source: str,
    field: str,
    value: str,
    status: str = "recorded",
    metadata_json: dict | None = None,
):
    return create_observation(
        db,
        source=source,
        field=field,
        value=value,
        status=status,
        metadata_json=metadata_json,
    )