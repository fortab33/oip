from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import relationship

from ..database import Base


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

    league_id = Column(
        Integer,
        ForeignKey("leagues.id"),
        nullable=True,
        index=True,
    )

    league = relationship(
        "League",
        back_populates="events",
    )