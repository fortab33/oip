from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)

from sqlalchemy.orm import relationship

from ..database import Base


class OddsHistory(Base):
    __tablename__ = "odds_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    odds_id = Column(
        Integer,
        ForeignKey("odds.id"),
        nullable=False,
        index=True,
    )

    match_id = Column(
        Integer,
        ForeignKey("matches.id"),
        nullable=False,
        index=True,
    )

    bookmaker_id = Column(
        Integer,
        ForeignKey("bookmakers.id"),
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

    line = Column(
        Float,
        nullable=True,
        index=True,
    )

    period = Column(
        String,
        nullable=False,
        default="FT",
        index=True,
    )

    previous_odds = Column(
        Float,
        nullable=False,
    )

    current_odds = Column(
        Float,
        nullable=False,
    )

    delta = Column(
        Float,
        nullable=False,
    )

    delta_percent = Column(
        Float,
        nullable=False,
    )

    movement = Column(
        String,
        nullable=False,
    )

    strength = Column(
        String,
        nullable=False,
    )

    velocity = Column(
        String,
        nullable=False,
        default="UNKNOWN",
    )

    bookmaker_weight = Column(
        Integer,
        nullable=False,
        default=40,
    )

    sharp_score = Column(
        Integer,
        nullable=False,
        default=0,
    )

    source = Column(
        String,
        nullable=False,
    )

    captured_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    odds = relationship(
        "Odds",
        back_populates="odds_history",
    )

    match = relationship(
        "Match",
        back_populates="odds_history",
    )

    bookmaker = relationship(
        "Bookmaker",
        back_populates="odds_history",
    )