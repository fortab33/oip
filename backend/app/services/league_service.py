from sqlalchemy.orm import Session

from ..models import League


def create_league(
    db: Session,
    sport_id: int,
    name: str,
    slug: str,
):
    league = League(
        sport_id=sport_id,
        name=name,
        slug=slug,
    )

    db.add(league)
    db.commit()
    db.refresh(league)

    return league


def get_league(
    db: Session,
    league_id: int,
):
    return (
        db.query(League)
        .filter(League.id == league_id)
        .first()
    )


def get_leagues(
    db: Session,
):
    return (
        db.query(League)
        .order_by(League.id)
        .all()
    )