from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    JSON,
    String,
)

from sqlalchemy.orm import relationship

from .database import Base


class Observation(Base):
    __tablename__ = "observations"

    id = Column(Integer, primary_key=True, index=True)

    source = Column(String, nullable=False, index=True)
    field = Column(String, nullable=False, index=True)
    value = Column(String, nullable=False)

    status = Column(String, nullable=False, default="recorded")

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


class Signal(Base):
    __tablename__ = "signals"

    id = Column(Integer, primary_key=True, index=True)

    signal_type = Column(String, nullable=False, index=True)
    source = Column(String, nullable=False, index=True)

    importance = Column(Integer, nullable=False, default=0)
    confidence = Column(Integer, nullable=False, default=0)

    reason = Column(String, nullable=False)

    payload = Column(
        JSON,
        nullable=False,
        default=dict,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    alert_type = Column(String, nullable=False, index=True)
    source = Column(String, nullable=False, index=True)

    priority = Column(String, nullable=False, default="normal")
    status = Column(String, nullable=False, default="new")

    reason = Column(String, nullable=False)

    payload = Column(
        JSON,
        nullable=False,
        default=dict,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )


class AlertHistory(Base):
    __tablename__ = "alert_history"

    id = Column(Integer, primary_key=True, index=True)

    alert_id = Column(Integer, nullable=False, index=True)

    old_status = Column(String, nullable=False)
    new_status = Column(String, nullable=False)

    action = Column(String, nullable=False)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )


class RuleMetric(Base):
    __tablename__ = "rule_metrics"

    id = Column(Integer, primary_key=True, index=True)

    rule_name = Column(String, nullable=False, index=True)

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


class Bookmaker(Base):
    __tablename__ = "bookmakers"

    id = Column(Integer, primary_key=True, index=True)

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


class Sport(Base):
    __tablename__ = "sports"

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

    leagues = relationship(
        "League",
        back_populates="sport",
        cascade="all, delete-orphan",
    )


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


class Match(Base):
    __tablename__ = "matches"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    league_id = Column(
        Integer,
        ForeignKey("leagues.id"),
        nullable=False,
        index=True,
    )

    home_team = Column(
        String,
        nullable=False,
    )

    away_team = Column(
        String,
        nullable=False,
    )

    start_time = Column(
        DateTime,
        nullable=False,
        index=True,
    )

    status = Column(
        String,
        nullable=False,
        default="scheduled",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    league = relationship(
        "League",
        back_populates="matches",
    )

    odds = relationship(
        "Odds",
        back_populates="match",
        cascade="all, delete-orphan",
    )

    odds_history = relationship(
        "OddsHistory",
        back_populates="match",
        cascade="all, delete-orphan",
    )


class Odds(Base):
    __tablename__ = "odds"

    id = Column(Integer, primary_key=True, index=True)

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


class OddsHistory(Base):
    __tablename__ = "odds_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    odds_id = Column(
        Integer,
        ForeignKey("odds.id"),
        nullable=False,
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
    )

    selection = Column(
        String,
        nullable=False,
    )

    previous_odds = Column(
        Float,
        nullable=False,
    )

    current_odds = Column(
        Float,
        nullable=False,
    )

    delta = Column(
        Float,
        nullable=False,
    )

    delta_percent = Column(
        Float,
        nullable=False,
    )

    movement = Column(
        String,
        nullable=False,
    )

    strength = Column(
        String,
        nullable=False,
    )

    source = Column(
        String,
        nullable=False,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    odds = relationship(
        "Odds",
        back_populates="odds_history",
    )

    match = relationship(
        "Match",
        back_populates="odds_history",
    )

    bookmaker = relationship(
        "Bookmaker",
        back_populates="odds_history",
    )