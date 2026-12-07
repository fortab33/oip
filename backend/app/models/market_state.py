# backend/app/models/market_state.py

from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Integer,
    String,
)

from ..database import Base


class MarketStateHistory(Base):
    __tablename__ = "market_state_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    match_id = Column(
        Integer,
        nullable=False,
        index=True,
    )

    bookmaker_id = Column(
        Integer,
        nullable=False,
        index=True,
    )

    market = Column(
        String,
        nullable=False,
        index=True,
    )

    selection = Column(
        String,
        nullable=False,
        index=True,
    )

    line = Column(
        Float,
        nullable=True,
    )

    state = Column(
        String,
        nullable=False,
        index=True,
    )

    confidence = Column(
        Float,
        nullable=False,
        default=100.0,
    )

    source = Column(
        String,
        nullable=False,
        default="detector",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
        index=True,
    )