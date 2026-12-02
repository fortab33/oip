from fastapi import APIRouter

from config import settings


router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "ok",
        "project": settings.app_name,
        "environment": settings.environment
    }
