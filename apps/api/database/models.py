from sqlalchemy import Column, Integer, String, DateTime, JSON

from database.base import Base


class Event(Base):

    __tablename__ = "events"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    event_type = Column(
        String,
        nullable=False
    )

    source = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        nullable=False
    )

    data = Column(
        JSON,
        nullable=True
    )


class Observation(Base):

    __tablename__ = "observations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    source = Column(
        String,
        nullable=False
    )

    field = Column(
        String,
        nullable=False
    )

    value = Column(
        String,
        nullable=False
    )

    observed_at = Column(
        DateTime,
        nullable=False
    )

    metadata_json = Column(
        JSON,
        nullable=True
    )


class Alert(Base):

    __tablename__ = "alerts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    alert_type = Column(
        String,
        nullable=False
    )

    severity = Column(
        String,
        nullable=False
    )

    message = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        nullable=False
    )

    metadata_json = Column(
        JSON,
        nullable=True
    )


class JobExecution(Base):

    __tablename__ = "job_executions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    job_name = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        nullable=False
    )

    started_at = Column(
        DateTime,
        nullable=False
    )

    finished_at = Column(
        DateTime,
        nullable=True
    )

    result_json = Column(
        JSON,
        nullable=True
    )

  class MarketEvent(Base):

    __tablename__ = "market_events"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    event_type = Column(
        String,
        nullable=False,
        index=True
    )

    source = Column(
        String,
        nullable=False,
        index=True
    )

    bookmaker = Column(
        String,
        nullable=True,
        index=True
    )

    market = Column(
        String,
        nullable=True,
        index=True
    )

    selection = Column(
        String,
        nullable=True
    )

    importance = Column(
        Integer,
        nullable=False,
        default=0
    )

    confidence = Column(
        Integer,
        nullable=False,
        default=0
    )

    observed_at = Column(
        DateTime,
        nullable=False,
        index=True
    )

    payload = Column(
        JSON,
        nullable=True
    )
