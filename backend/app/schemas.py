from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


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

    model_config = ConfigDict(from_attributes=True)


class EventCreate(BaseModel):
    event_type: str
    source: str
    importance: int = 0
    confidence: int = 100
    payload: dict[str, Any] = Field(default_factory=dict)
    league_id: int | None = None


class EventResponse(BaseModel):
    id: int
    event_type: str
    source: str
    importance: int
    confidence: int
    created_at: datetime
    payload: dict[str, Any]
    league_id: int | None = None

    model_config = ConfigDict(from_attributes=True)


class SignalResponse(BaseModel):
    id: int
    signal_type: str
    source: str
    importance: int
    confidence: int
    reason: str
    created_at: datetime
    payload: dict[str, Any]

    model_config = ConfigDict(from_attributes=True)


class AlertResponse(BaseModel):
    id: int
    alert_type: str
    source: str
    priority: str
    status: str
    reason: str
    created_at: datetime
    payload: dict[str, Any]

    model_config = ConfigDict(from_attributes=True)


class AlertHistoryResponse(BaseModel):
    id: int
    alert_id: int
    old_status: str
    new_status: str
    action: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class RuleMetricResponse(BaseModel):
    id: int
    rule_name: str
    signals_created: int
    alerts_created: int
    alerts_resolved: int
    accuracy: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class BookmakerCreate(BaseModel):
    name: str
    country: str | None = None
    website: str | None = None
    active: bool = True


class BookmakerResponse(BaseModel):
    id: int
    name: str
    country: str | None = None
    website: str | None = None
    active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class BookmakerUpdate(BaseModel):
    name: str
    country: str | None = None
    website: str | None = None
    active: bool = True


class SportCreate(BaseModel):
    name: str
    slug: str


class SportUpdate(BaseModel):
    name: str
    slug: str


class SportResponse(BaseModel):
    id: int
    name: str
    slug: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class LeagueCreate(BaseModel):
    sport_id: int
    name: str
    slug: str


class LeagueResponse(BaseModel):
    id: int
    sport_id: int
    name: str
    slug: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class MatchCreate(BaseModel):
    league_id: int
    home_team: str
    away_team: str
    start_time: datetime
    status: str = "scheduled"


class MatchUpdate(BaseModel):
    league_id: int
    home_team: str
    away_team: str
    start_time: datetime
    status: str


class MatchResponse(BaseModel):
    id: int
    league_id: int
    home_team: str
    away_team: str
    start_time: datetime
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)