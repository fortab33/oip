from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
)

from sqlalchemy.orm import relationship

from ..database import Base


class ApiUsage(Base):
    __tablename__ = "api_usage"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    provider_id = Column(
        Integer,
        ForeignKey("providers.id"),
        nullable=False,
        index=True,
    )

    year = Column(
        Integer,
        nullable=False,
    )

    month = Column(
        Integer,
        nullable=False,
    )

    requests_used = Column(
        Integer,
        default=0,
    )

    credits_used = Column(
        Integer,
        default=0,
    )

    last_request_at = Column(
        DateTime,
        nullable=True,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    provider = relationship(
        "Provider",
    )