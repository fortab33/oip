from fastapi import FastAPI

from config import settings


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "project": settings.app_name,
        "environment": settings.environment
    }
