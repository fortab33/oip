from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from ..database import Base


class Bookmaker(Base):
    __tablename__ = "bookmakers"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    name = Column(
        String,
        unique=True,
        nullable=False,
    )

    country = Column(
        String,
        nullable=True,
    )

    website = Column(
        String,
        nullable=True,
    )

    active = Column(
        Boolean,
        default=True,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    odds = relationship(
        "Odds",
        back_populates="bookmaker",
        cascade="all, delete-orphan",
    )

    odds_history = relationship(
        "OddsHistory",
        back_populates="bookmaker",
        cascade="all, delete-orphan",
    )