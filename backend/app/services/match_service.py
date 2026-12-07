from sqlalchemy.orm import Session

from ..models import Match


def create_match(
    db: Session,
    *,
    league_id: int,
    home_team: str,
    away_team: str,
    start_time,
    status: str = "scheduled",
):

    match = Match(
        league_id=league_id,
        home_team=home_team,
        away_team=away_team,
        start_time=start_time,
        status=status,
    )

    db.add(match)
    db.commit()
    db.refresh(match)

    return match


def get_match(
    db: Session,
    match_id: int,
):
    return (
        db.query(Match)
        .filter(
            Match.id == match_id,
        )
        .first()
    )


def get_matches(
    db: Session,
):
    return (
        db.query(Match)
        .order_by(
            Match.start_time,
        )
        .all()
    )


def get_or_create_match(
    db: Session,
    *,
    league_id: int,
    home_team: str,
    away_team: str,
    start_time,
):

    match = (
        db.query(Match)
        .filter(
            Match.league_id == league_id,
            Match.home_team == home_team,
            Match.away_team == away_team,
        )
        .first()
    )

    if match:
        return match

    return create_match(
        db,
        league_id=league_id,
        home_team=home_team,
        away_team=away_team,
        start_time=start_time,
    )