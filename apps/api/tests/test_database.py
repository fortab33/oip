from database.session import SessionLocal


def test_database_session():

    db = SessionLocal()

    assert db is not None

    db.close()
