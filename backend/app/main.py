from random import randint

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import Base, SessionLocal, engine
from .models import (
    Alert,
    AlertHistory,
    Event,
    Observation,
    RuleMetric,
    Signal,
)
from .schemas import (
    AlertHistoryResponse,
    AlertResponse,
    EventResponse,
    ObservationCreate,
    ObservationResponse,
    RuleMetricResponse,
    SignalResponse,
)
from .services.alert_service import (
    acknowledge_alert,
    resolve_alert,
)
from .services.observation_service import create_observation
from .services.pipeline_runner import run_demo_pipeline

from .models import Bookmaker

Base.metadata.create_all(bind=engine)


app = FastAPI(title="OIP API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5173",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {
        "message": "Open Intelligence Platform API"
    }


@app.get("/status")
def status():
    return {
        "status": "online",
        "alerts": randint(0, 6),
        "observations": randint(10, 100),
        "users": randint(1, 10)
    }


@app.post(
    "/observations",
    response_model=ObservationResponse
)
def create_observation_endpoint(
    payload: ObservationCreate,
    db: Session = Depends(get_db)
):
    return create_observation(
        db,
        source=payload.source,
        field=payload.field,
        value=payload.value,
        status=payload.status,
        metadata_json=payload.metadata_json,
    )


@app.get(
    "/observations",
    response_model=list[ObservationResponse]
)
def get_observations(
    db: Session = Depends(get_db)
):
    return (
        db.query(Observation)
        .order_by(Observation.created_at.desc())
        .all()
    )


@app.get(
    "/events",
    response_model=list[EventResponse]
)
def get_events(
    db: Session = Depends(get_db)
):
    return (
        db.query(Event)
        .order_by(Event.created_at.desc())
        .all()
    )


@app.get(
    "/signals",
    response_model=list[SignalResponse]
)
def get_signals(
    db: Session = Depends(get_db)
):
    return (
        db.query(Signal)
        .order_by(Signal.created_at.desc())
        .all()
    )


@app.get(
    "/alerts",
    response_model=list[AlertResponse]
)
def get_alerts(
    db: Session = Depends(get_db)
):
    return (
        db.query(Alert)
        .order_by(Alert.created_at.desc())
        .all()
    )


@app.get(
    "/alerts/{alert_id}/history",
    response_model=list[AlertHistoryResponse]
)
def get_alert_history(
    alert_id: int,
    db: Session = Depends(get_db),
):
    return (
        db.query(AlertHistory)
        .filter(
            AlertHistory.alert_id == alert_id
        )
        .order_by(
            AlertHistory.created_at.asc()
        )
        .all()
    )


@app.post(
    "/alerts/{alert_id}/ack",
    response_model=AlertResponse
)
def acknowledge(
    alert_id: int,
    db: Session = Depends(get_db)
):
    return acknowledge_alert(
        db,
        alert_id,
    )


@app.post(
    "/alerts/{alert_id}/resolve",
    response_model=AlertResponse
)
def resolve(
    alert_id: int,
    db: Session = Depends(get_db)
):
    return resolve_alert(
        db,
        alert_id,
    )


@app.get(
    "/metrics/rules",
    response_model=list[RuleMetricResponse]
)
def get_rule_metrics(
    db: Session = Depends(get_db)
):
    return (
        db.query(RuleMetric)
        .order_by(RuleMetric.created_at.desc())
        .all()
    )


@app.post(
    "/pipeline/run",
    response_model=list[ObservationResponse]
)
def run_pipeline(
    db: Session = Depends(get_db)
):
    return run_demo_pipeline(db)

@app.get(
    "/bookmakers",
    response_model=list[BookmakerResponse],
)
def get_bookmakers(
    db: Session = Depends(get_db),
):
    return (
        db.query(Bookmaker)
        .order_by(Bookmaker.name.asc())
        .all()
    )