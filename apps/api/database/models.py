from sqlalchemy import Column, Integer, String, DateTime, JSON

from database.base import Base


class Event(Base):

    __tablename__ = "events"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    event_type = Column(
        String,
        nullable=False
    )

    source = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        nullable=False
    )

    data = Column(
        JSON,
        nullable=True
    )


class Observation(Base):

    __tablename__ = "observations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    source = Column(
        String,
        nullable=False
    )

    field = Column(
        String,
        nullable=False
    )

    value = Column(
        String,
        nullable=False
    )

    observed_at = Column(
        DateTime,
        nullable=False
    )

    metadata = Column(
        JSON,
        nullable=True
    )
