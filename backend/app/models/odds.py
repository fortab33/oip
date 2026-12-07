from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)

from sqlalchemy.orm import relationship

from ..database import Base


class Odds(Base):
    __tablename__ = "odds"

    id = Column(
        Integer,
        primary_key=True,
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
        index=True,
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

    odds = Column(
        Float,
        nullable=False,
    )

    active = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    match = relationship(
        "Match",
        back_populates="odds",
    )

    bookmaker = relationship(
        "Bookmaker",
        back_populates="odds",
    )

    odds_history = relationship(
        "OddsHistory",
        back_populates="odds",
        cascade="all, delete-orphan",
    )