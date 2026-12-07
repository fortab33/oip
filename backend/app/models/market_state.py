from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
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

    market = Column(
        String,
        nullable=False,
    )

    selection = Column(
        String,
        nullable=False,
    )

    state = Column(
        String,
        nullable=False,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )