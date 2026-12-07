from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ...database import get_db
from ...services.provider_service import create_provider


router = APIRouter(
    prefix="/providers",
    tags=["providers"],
)


@router.post("/create-test")
def create_test_provider(
    db: Session = Depends(get_db),
):
    provider = create_provider(
        db=db,
        name="SharpAPI",
        provider_type="odds_api",
        base_url="https://api.sharpapi.com",
        api_key_env="SHARP_API_KEY",
        priority=1,
        monthly_limit=5000,
        daily_limit=200,
        request_cost=1,
    )

    return {
        "id": provider.id,
        "name": provider.name,
        "monthly_limit": provider.monthly_limit,
        "enabled": provider.enabled,
    }