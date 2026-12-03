from datetime import datetime
from pydantic import BaseModel


class ObservationCreate(BaseModel):
    type: str
    status: str


class ObservationResponse(BaseModel):
    id: int
    type: str
    status: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }