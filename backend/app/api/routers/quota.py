from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ...database import get_db
from ...services.provider_service import get_provider
from ...services.quota_service import (
    get_current_usage,
    register_request,
    remaining_requests,
    usage_percent,
    recommended_interval_minutes,
)


router = APIRouter(
    prefix="/quota",
    tags=["quota"],
)


@router.get("/status/{provider_id}")
def quota_status(
    provider_id: int,
    db: Session = Depends(get_db),
):
    provider = get_provider(
        db,
        provider_id,
    )

    if not provider:
        raise HTTPException(
            status_code=404,
            detail="Provider not found",
        )

    usage = get_current_usage(
        db,
        provider,
    )

    return {
        "provider": provider.name,
        "monthly_limit": provider.monthly_limit,
        "requests_used": usage.requests_used,
        "remaining": remaining_requests(
            db,
            provider,
        ),
        "usage_percent": usage_percent(
            db,
            provider,
        ),
        "recommended_interval_minutes": recommended_interval_minutes(
            db,
            provider,
        ),
    }


@router.post("/register/{provider_id}")
def quota_register(
    provider_id: int,
    db: Session = Depends(get_db),
):
    provider = get_provider(
        db,
        provider_id,
    )

    if not provider:
        raise HTTPException(
            status_code=404,
            detail="Provider not found",
        )

    usage = register_request(
        db,
        provider,
    )

    return {
        "provider": provider.name,
        "requests_used": usage.requests_used,
        "credits_used": usage.credits_used,
    }