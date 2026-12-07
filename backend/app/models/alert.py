from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, JSON, String

from ..database import Base


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    alert_type = Column(
        String,
        nullable=False,
        index=True,
    )

    source = Column(
        String,
        nullable=False,
        index=True,
    )

    priority = Column(
        String,
        nullable=False,
        default="normal",
    )

    status = Column(
        String,
        nullable=False,
        default="new",
    )

    reason = Column(
        String,
        nullable=False,
    )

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

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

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