from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ObservationCreate(BaseModel):
    source: str
    field: str
    value: str
    status: str = "recorded"
    metadata_json: dict[str, Any] = Field(default_factory=dict)


class ObservationResponse(BaseModel):
    id: int
    source: str
    field: str
    value: str
    status: str
    created_at: datetime
    metadata_json: dict[str, Any]

    model_config = {
        "from_attributes": True
    }


class EventResponse(BaseModel):
    id: int
    event_type: str
    source: str
    importance: int
    confidence: int
    created_at: datetime
    payload: dict[str, Any]

    model_config = {
        "from_attributes": True
    }


class SignalResponse(BaseModel):
    id: int
    signal_type: str
    source: str
    importance: int
    confidence: int
    reason: str
    created_at: datetime
    payload: dict[str, Any]

    model_config = {
        "from_attributes": True
    }


class AlertResponse(BaseModel):
    id: int
    alert_type: str
    source: str
    priority: str
    status: str
    reason: str
    created_at: datetime
    payload: dict[str, Any]

    model_config = {
        "from_attributes": True
    }


class AlertHistoryResponse(BaseModel):
    id: int
    alert_id: int
    old_status: str
    new_status: str
    action: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class RuleMetricResponse(BaseModel):
    id: int
    rule_name: str
    signals_created: int
    alerts_created: int
    alerts_resolved: int
    accuracy: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class BookmakerResponse(BaseModel):
    id: int
    name: str
    country: str | None = None
    website: str | None = None
    active: bool

    model_config = ConfigDict(
        from_attributes=True
    )