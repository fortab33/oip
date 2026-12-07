from sqlalchemy.orm import Session

from ..models import Bookmaker


def get_bookmakers(db: Session):
    return (
        db.query(Bookmaker)
        .order_by(Bookmaker.name.asc())
        .all()
    )


def get_bookmaker(
    db: Session,
    bookmaker_id: int,
):
    return (
        db.query(Bookmaker)
        .filter(Bookmaker.id == bookmaker_id)
        .first()
    )


def create_bookmaker(
    db: Session,
    *,
    name: str,
    country: str | None = None,
    website: str | None = None,
    active: bool = True,
):
    bookmaker = Bookmaker(
        name=name,
        country=country,
        website=website,
        active=active,
    )

    db.add(bookmaker)
    db.commit()
    db.refresh(bookmaker)

    return bookmaker


def update_bookmaker(
    db: Session,
    bookmaker: Bookmaker,
    *,
    name: str,
    country: str | None,
    website: str | None,
    active: bool,
):
    bookmaker.name = name
    bookmaker.country = country
    bookmaker.website = website
    bookmaker.active = active

    db.commit()
    db.refresh(bookmaker)

    return bookmaker


def delete_bookmaker(
    db: Session,
    bookmaker: Bookmaker,
):
    db.delete(bookmaker)
    db.commit()

def get_or_create_bookmaker(
    db: Session,
    name: str,
):
    bookmaker = (
        db.query(Bookmaker)
        .filter(
            Bookmaker.name == name,
        )
        .first()
    )

    if bookmaker:
        return bookmaker

    bookmaker = Bookmaker(
        name=name,
        active=True,
    )

    db.add(bookmaker)
    db.commit()
    db.refresh(bookmaker)

    return bookmaker