from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from ..database import Base


class League(Base):
    __tablename__ = "leagues"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    sport_id = Column(
        Integer,
        ForeignKey("sports.id"),
        nullable=False,
        index=True,
    )

    name = Column(
        String,
        nullable=False,
    )

    slug = Column(
        String,
        unique=True,
        nullable=False,
        index=True,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    sport = relationship(
        "Sport",
        back_populates="leagues",
    )

    events = relationship(
        "Event",
        back_populates="league",
        cascade="all, delete-orphan",
    )

    matches = relationship(
        "Match",
        back_populates="league",
        cascade="all, delete-orphan",
    )