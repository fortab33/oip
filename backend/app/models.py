from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from .database import Base


class Observation(Base):
    __tablename__ = "observations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    type = Column(
        String,
        default="System Scan"
    )

    status = Column(
        String,
        default="Recorded"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )