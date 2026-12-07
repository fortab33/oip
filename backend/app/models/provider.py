from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    Integer,
    String,
)

from ..database import Base


class Provider(Base):
    __tablename__ = "providers"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    name = Column(
        String,
        nullable=False,
        unique=True,
        index=True,
    )

    provider_type = Column(
        String,
        nullable=False,
    )

    base_url = Column(
        String,
        nullable=True,
    )

    api_key_env = Column(
        String,
        nullable=True,
    )

    enabled = Column(
        Boolean,
        default=True,
    )

    priority = Column(
        Integer,
        default=1,
    )

    monthly_limit = Column(
        Integer,
        nullable=True,
    )

    daily_limit = Column(
        Integer,
        nullable=True,
    )

    request_cost = Column(
        Float,
        default=1.0,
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