from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from ..models import (
    Bookmaker,
    Sport,
    League,
    Match,
    Odds,
)


def create_test_data(db: Session):

    bookmaker = (
        db.query(Bookmaker)
        .filter(Bookmaker.name == "Pinnacle Test")
        .first()
    )

    if not bookmaker:
        bookmaker = Bookmaker(
            name="Pinnacle Test",
            country="Global",
            website="https://pinnacle.com",
        )

        db.add(bookmaker)
        db.commit()
        db.refresh(bookmaker)


    sport = (
        db.query(Sport)
        .filter(Sport.slug == "football")
        .first()
    )

    if not sport:
        sport = Sport(
            name="Football",
            slug="football",
        )

        db.add(sport)
        db.commit()
        db.refresh(sport)


    league = (
        db.query(League)
        .filter(
            League.slug == "premier-test-league"
        )
        .first()
    )

    if not league:
        league = League(
            sport_id=sport.id,
            name="Premier Test League",
            slug="premier-test-league",
        )

        db.add(league)
        db.commit()
        db.refresh(league)


    match = Match(
        league_id=league.id,
        home_team="Team A",
        away_team="Team B",
        start_time=datetime.utcnow() + timedelta(days=1),
        status="scheduled",
    )

    db.add(match)
    db.commit()
    db.refresh(match)


    odds = Odds(
        match_id=match.id,
        bookmaker_id=bookmaker.id,
        market="1X2",
        selection="HOME",
        odds=2.10,
    )

    db.add(odds)
    db.commit()
    db.refresh(odds)

    return odds