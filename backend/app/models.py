from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, JSON, String

from .database import Base


class Observation(Base):
    __tablename__ = "observations"

    id = Column(Integer, primary_key=True, index=True)

    source = Column(String, nullable=False, index=True)

    field = Column(String, nullable=False, index=True)

    value = Column(String, nullable=False)

    status = Column(String, nullable=False, default="recorded")

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    metadata_json = Column(
        JSON,
        nullable=False,
        default=dict,
    )


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    event_type = Column(String, nullable=False, index=True)

    source = Column(String, nullable=False, index=True)

    importance = Column(Integer, nullable=False, default=0)

    confidence = Column(Integer, nullable=False, default=100)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    payload = Column(
        JSON,
        nullable=False,
        default=dict,
    )


class Signal(Base):
    __tablename__ = "signals"

    id = Column(Integer, primary_key=True, index=True)

    signal_type = Column(String, nullable=False, index=True)

    source = Column(String, nullable=False, index=True)

    importance = Column(Integer, nullable=False, default=0)

    confidence = Column(Integer, nullable=False, default=0)

    reason = Column(String, nullable=False)

    payload = Column(
        JSON,
        nullable=False,
        default=dict,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    alert_type = Column(String, nullable=False, index=True)

    source = Column(String, nullable=False, index=True)

    priority = Column(String, nullable=False, default="normal")

    status = Column(String, nullable=False, default="new")

    reason = Column(String, nullable=False)

    payload = Column(
        JSON,
        nullable=False,
        default=dict,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )


class AlertHistory(Base):
    __tablename__ = "alert_history"

    id = Column(Integer, primary_key=True, index=True)

    alert_id = Column(
        Integer,
        nullable=False,
        index=True,
    )

    old_status = Column(
        String,
        nullable=False,
    )

    new_status = Column(
        String,
        nullable=False,
    )

    action = Column(
        String,
        nullable=False,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

class RuleMetric(Base):
    __tablename__ = "rule_metrics"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    rule_name = Column(
        String,
        nullable=False,
        index=True
    )

    signals_created = Column(
        Integer,
        nullable=False,
        default=0
    )

    alerts_created = Column(
        Integer,
        nullable=False,
        default=0
    )

    alerts_resolved = Column(
        Integer,
        nullable=False,
        default=0
    )

    accuracy = Column(
        Integer,
        nullable=False,
        default=0
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

class Bookmaker(Base):
    __tablename__ = "bookmakers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, unique=True, nullable=False)

    country = Column(String, nullable=True)

    website = Column(String, nullable=True)

    active = Column(Boolean, default=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )