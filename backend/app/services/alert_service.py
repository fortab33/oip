from sqlalchemy.orm import Session

from ..models import Signal, Alert


MIN_IMPORTANCE = 70


def _is_duplicate_alert(
    db: Session,
    signal: Signal,
):
    payload = signal.payload or {}

    history_id = payload.get(
        "history_id"
    )

    match_id = payload.get(
        "match_id"
    )

    alerts = (
        db.query(Alert)
        .filter(
            Alert.alert_type == signal.signal_type,
            Alert.source == signal.source,
            Alert.reason == signal.reason,
            Alert.status == "new",
        )
        .all()
    )

    for alert in alerts:
        alert_payload = alert.payload or {}

        if (
            alert_payload.get("history_id") == history_id
            and alert_payload.get("match_id") == match_id
        ):
            return True

    return False


def create_alert(
    db: Session,
    signal: Signal,
):
    if signal.importance < MIN_IMPORTANCE:
        return None

    if _is_duplicate_alert(
        db,
        signal,
    ):
        return None

    alert = Alert(
        alert_type=signal.signal_type,
        source=signal.source,
        priority="high",
        status="new",
        reason=signal.reason,
        payload=signal.payload,
    )

    db.add(alert)

    db.commit()

    db.refresh(alert)

    return alert


def create_alert_from_signal(
    db: Session,
    signal: Signal,
):
    return create_alert(
        db,
        signal,
    )


def acknowledge_alert(
    db: Session,
    alert: Alert,
):
    alert.status = "acknowledged"

    db.commit()
    db.refresh(alert)

    return alert


def resolve_alert(
    db: Session,
    alert: Alert,
):
    alert.status = "resolved"

    db.commit()
    db.refresh(alert)

    return alert