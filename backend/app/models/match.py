from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class Match(Base):
    __tablename__ = "matches"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    league_id = Column(
        Integer,
        ForeignKey("leagues.id"),
        nullable=False,
        index=True,
    )

    home_team = Column(
        String,
        nullable=False,
    )

    away_team = Column(
        String,
        nullable=False,
    )

    start_time = Column(
        DateTime,
        nullable=False,
        index=True,
    )

    status = Column(
        String,
        nullable=False,
        default="scheduled",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    league = relationship(
        "League",
        back_populates="matches",
    )

    odds = relationship(
        "Odds",
        back_populates="match",
        cascade="all, delete-orphan",
    )

    odds_history = relationship(
        "OddsHistory",
        back_populates="match",
        cascade="all, delete-orphan",
    )