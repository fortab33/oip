from sqlalchemy.orm import Session

from ..models import Alert, AlertHistory


def create_alert(
    db: Session,
    *,
    alert_type: str,
    source: str,
    priority: str,
    status: str = "new",
    reason: str,
    payload: dict | None = None,
):
    alert = Alert(
        alert_type=alert_type,
        source=source,
        priority=priority,
        status=status,
        reason=reason,
        payload=payload or {},
    )

    db.add(alert)
    db.commit()
    db.refresh(alert)

    history = AlertHistory(
        alert_id=alert.id,
        old_status="created",
        new_status=status,
        action="create",
    )

    db.add(history)
    db.commit()

    return alert


def update_alert_status(
    db: Session,
    *,
    alert_id: int,
    status: str,
    action: str,
):
    alert = (
        db.query(Alert)
        .filter(Alert.id == alert_id)
        .first()
    )

    if alert is None:
        return None

    old_status = alert.status

    alert.status = status

    db.commit()
    db.refresh(alert)

    history = AlertHistory(
        alert_id=alert.id,
        old_status=old_status,
        new_status=status,
        action=action,
    )

    db.add(history)
    db.commit()

    return alert


def acknowledge_alert(
    db: Session,
    alert_id: int,
):
    return update_alert_status(
        db,
        alert_id=alert_id,
        status="acknowledged",
        action="acknowledge",
    )


def resolve_alert(
    db: Session,
    alert_id: int,
):
    return update_alert_status(
        db,
        alert_id=alert_id,
        status="resolved",
        action="resolve",
    )