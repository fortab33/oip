from fastapi import FastAPI

from config import settings
from routes.health import router as health_router
from database.init_db import init_database


init_database()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)


app.include_router(
    health_router
)
