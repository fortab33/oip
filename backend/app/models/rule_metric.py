from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String

from ..database import Base


class RuleMetric(Base):
    __tablename__ = "rule_metrics"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    rule_name = Column(
        String,
        nullable=False,
        index=True,
    )

    signals_created = Column(
        Integer,
        nullable=False,
        default=0,
    )

    alerts_created = Column(
        Integer,
        nullable=False,
        default=0,
    )

    alerts_resolved = Column(
        Integer,
        nullable=False,
        default=0,
    )

    accuracy = Column(
        Integer,
        nullable=False,
        default=0,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )