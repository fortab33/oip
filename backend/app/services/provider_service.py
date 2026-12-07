from sqlalchemy.orm import Session

from ..models import Provider


def create_provider(
    db: Session,
    *,
    name: str,
    provider_type: str,
    base_url: str | None = None,
    api_key_env: str | None = None,
    priority: int = 1,
    monthly_limit: int | None = None,
    daily_limit: int | None = None,
    request_cost: float = 1.0,
):
    provider = Provider(
        name=name,
        provider_type=provider_type,
        base_url=base_url,
        api_key_env=api_key_env,
        priority=priority,
        monthly_limit=monthly_limit,
        daily_limit=daily_limit,
        request_cost=request_cost,
        enabled=True,
    )

    db.add(provider)
    db.commit()
    db.refresh(provider)

    return provider


def get_provider(
    db: Session,
    provider_id: int,
):
    return (
        db.query(Provider)
        .filter(
            Provider.id == provider_id,
        )
        .first()
    )


def get_provider_by_name(
    db: Session,
    name: str,
):
    return (
        db.query(Provider)
        .filter(
            Provider.name == name,
        )
        .first()
    )


def get_active_providers(
    db: Session,
):
    return (
        db.query(Provider)
        .filter(
            Provider.enabled == True,
        )
        .order_by(
            Provider.priority.asc(),
        )
        .all()
    )


def update_provider_status(
    db: Session,
    provider: Provider,
    enabled: bool,
):
    provider.enabled = enabled

    db.commit()
    db.refresh(provider)

    return provider


def delete_provider(
    db: Session,
    provider: Provider,
):
    db.delete(provider)
    db.commit()

    return True