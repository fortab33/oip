from .market_capture_service import (
    save_event,
    save_odds_history,
)

from ..database import SessionLocal


def run_test():
    db = SessionLocal()

    try:
        event = save_event(
            db,
            {
                "provider": "SharpAPI",
                "external_id": "test-001",
                "name": "Team A vs Team B",
                "sport": "football",
                "league": "Test League",
            },
        )

        print(
            "EVENT CREATED:",
            event.id,
        )


        history = save_odds_history(
            db,
            odds_id=1,
            match_id=1,
            bookmaker_id=1,
            market="1X2",
            selection="HOME",
            previous_odds=2.10,
            current_odds=1.90,
            movement="drop",
            strength="strong",
            source="SharpAPI",
        )

        print(
            "ODDS HISTORY CREATED:",
            history.id,
        )


    finally:
        db.close()


if __name__ == "__main__":
    run_test()