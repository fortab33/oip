from sqlalchemy.orm import Session

from ..models import Odds
from .history_service import create_odds_history


def create_odds(
    db: Session,
    *,
    match_id: int,
    bookmaker_id: int,
    market: str,
    selection: str,
    odds_value: float,
):
    odds = Odds(
        match_id=match_id,
        bookmaker_id=bookmaker_id,
        market=market,
        selection=selection,
        odds=odds_value,
    )

    db.add(odds)
    db.commit()
    db.refresh(odds)

    return odds


def get_or_create_odds(
    db: Session,
    *,
    match_id: int,
    bookmaker_id: int,
    market: str,
    selection: str,
    odds_value: float,
):

    odds = (
        db.query(Odds)
        .filter(
            Odds.match_id == match_id,
            Odds.bookmaker_id == bookmaker_id,
            Odds.market == market,
            Odds.selection == selection,
        )
        .first()
    )

    if not odds:
        odds = create_odds(
            db,
            match_id=match_id,
            bookmaker_id=bookmaker_id,
            market=market,
            selection=selection,
            odds_value=odds_value,
        )

        create_odds_history(
            db,
            odds,
            odds_value,
            source="SharpAPI",
        )

        return odds

    if odds.odds != odds_value:

        create_odds_history(
            db,
            odds,
            odds_value,
            source="SharpAPI",
        )

    return odds