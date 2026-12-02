from datetime import datetime

from pydantic import BaseModel


class ObservationSchema(BaseModel):

    id: int

    source: str

    field: str

    value: str

    observed_at: datetime

    metadata_json: dict | None = None

    class Config:

        from_attributes = True
