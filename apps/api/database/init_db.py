from database.session import engine
from database.base import Base

from database import models


def init_database():
    Base.metadata.create_all(
        bind=engine
    )
