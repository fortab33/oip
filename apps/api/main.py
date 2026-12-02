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


from api.routes import (
    observations,
    alerts,
    status
)


app.include_router(
    observations.router
)

app.include_router(
    alerts.router
)

app.include_router(
    status.router
)
