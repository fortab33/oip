from datetime import datetime, time

from sqlalchemy.orm import Session

from ..services.provider_service import get_active_providers
from ..services.quota_service import (
    can_make_request,
    recommended_interval_minutes,
)


START_TIME = time(
    12,
    0,
)

END_TIME = time(
    22,
    0,
)


def is_monitoring_time():
    now = datetime.now().time()

    return START_TIME <= now <= END_TIME


def get_available_providers(
    db: Session,
):
    if not is_monitoring_time():
        return []

    providers = get_active_providers(
        db,
    )

    available = []

    for provider in providers:
        if can_make_request(
            db,
            provider,
        ):
            available.append(
                {
                    "provider": provider,
                    "interval_minutes": recommended_interval_minutes(
                        db,
                        provider,
                    ),
                }
            )

    return available