from database.init_db import init_database
from database.session import SessionLocal
from services.event_service import create_event


def test_create_event():

    init_database()

    db = SessionLocal()

    event = create_event(
        db,
        "test_event",
        "test_source",
        {
            "message": "hello OIP"
        }
    )

    assert event.id is not None
    assert event.event_type == "test_event"

    db.close()
