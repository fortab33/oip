from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, JSON, String

from ..database import Base


class Signal(Base):
    __tablename__ = "signals"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    signal_type = Column(
        String,
        nullable=False,
        index=True,
    )

    source = Column(
        String,
        nullable=False,
        index=True,
    )

    importance = Column(
        Integer,
        nullable=False,
        default=0,
    )

    confidence = Column(
        Integer,
        nullable=False,
        default=0,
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