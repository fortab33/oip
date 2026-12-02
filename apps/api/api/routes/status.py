from datetime import datetime

from fastapi import APIRouter


router = APIRouter(
    prefix="/status",
    tags=["status"]
)


@router.get("/")
def get_status():

    return {
        "system": "OIP",
        "status": "healthy",
        "timestamp": datetime.utcnow()
    }
