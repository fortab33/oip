from sqlalchemy.orm import Session

from ..models import Sport


def create_sport(
    db: Session,
    *,
    name: str,
    slug: str,
):
    sport = Sport(
        name=name,
        slug=slug,
    )

    db.add(sport)
    db.commit()
    db.refresh(sport)

    return sport


def get_sports(db: Session):
    return (
        db.query(Sport)
        .order_by(Sport.name.asc())
        .all()
    )


def get_sport(
    db: Session,
    sport_id: int,
):
    return (
        db.query(Sport)
        .filter(Sport.id == sport_id)
        .first()
    )


def update_sport(
    db: Session,
    sport: Sport,
    *,
    name: str,
    slug: str,
):
    sport.name = name
    sport.slug = slug

    db.commit()
    db.refresh(sport)

    return sport


def delete_sport(
    db: Session,
    sport: Sport,
):
    db.delete(sport)
    db.commit()