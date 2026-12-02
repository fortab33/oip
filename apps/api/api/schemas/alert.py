from datetime import datetime

from pydantic import BaseModel


class AlertSchema(BaseModel):

    id: int

    alert_type: str

    severity: str

    message: str

    created_at: datetime

    metadata_json: dict | None = None

    class Config:

        from_attributes = True
