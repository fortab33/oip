from datetime import datetime

from sqlalchemy.orm import Session

from ..models import ApiUsage, Provider


MIN_INTERVAL_MINUTES = 5
MAX_INTERVAL_MINUTES = 120


def get_current_usage(
    db: Session,
    provider: Provider,
):
    now = datetime.utcnow()

    usage = (
        db.query(ApiUsage)
        .filter(
            ApiUsage.provider_id == provider.id,
            ApiUsage.year == now.year,
            ApiUsage.month == now.month,
        )
        .first()
    )

    if not usage:
        usage = ApiUsage(
            provider_id=provider.id,
            year=now.year,
            month=now.month,
            requests_used=0,
            credits_used=0,
        )

        db.add(usage)
        db.commit()
        db.refresh(usage)

    return usage


def can_make_request(
    db: Session,
    provider: Provider,
):
    if not provider.enabled:
        return False

    if provider.monthly_limit is None:
        return True

    usage = get_current_usage(
        db,
        provider,
    )

    return usage.requests_used < provider.monthly_limit


def register_request(
    db: Session,
    provider: Provider,
):
    usage = get_current_usage(
        db,
        provider,
    )

    usage.requests_used += 1
    usage.credits_used += provider.request_cost
    usage.last_request_at = datetime.utcnow()

    db.commit()

    return usage


def remaining_requests(
    db: Session,
    provider: Provider,
):
    if provider.monthly_limit is None:
        return None

    usage = get_current_usage(
        db,
        provider,
    )

    return max(
        0,
        provider.monthly_limit - usage.requests_used,
    )


def usage_percent(
    db: Session,
    provider: Provider,
):
    if provider.monthly_limit is None:
        return 0

    usage = get_current_usage(
        db,
        provider,
    )

    return round(
        (usage.requests_used / provider.monthly_limit) * 100,
        2,
    )


def recommended_interval_minutes(
    db: Session,
    provider: Provider,
):
    remaining = remaining_requests(
        db,
        provider,
    )

    if remaining is None:
        return 15

    if remaining <= 0:
        return MAX_INTERVAL_MINUTES

    now = datetime.utcnow()

    monitoring_minutes = 10 * 60

    requests_per_day = remaining / max(
        1,
        30 - now.day,
    )

    if requests_per_day <= 1:
        return MAX_INTERVAL_MINUTES

    interval = monitoring_minutes / requests_per_day

    return max(
        MIN_INTERVAL_MINUTES,
        min(
            MAX_INTERVAL_MINUTES,
            round(interval),
        ),
    )