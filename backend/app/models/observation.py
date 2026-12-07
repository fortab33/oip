from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, JSON, String

from ..database import Base


class Observation(Base):
    __tablename__ = "observations"

    id = Column(Integer, primary_key=True, index=True)

    source = Column(String, nullable=False, index=True)
    field = Column(String, nullable=False, index=True)
    value = Column(String, nullable=False)

    status = Column(
        String,
        nullable=False,
        default="recorded",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    metadata_json = Column(
        JSON,
        nullable=False,
        default=dict,
    )