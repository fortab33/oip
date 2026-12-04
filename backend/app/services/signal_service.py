from sqlalchemy.orm import Session

from ..models import Signal
from ..rules.alert_engine import evaluate_signal
from .alert_service import create_alert
from .metrics_service import (
    increment_alert,
    increment_signal,
)




def create_signal(
    db: Session,
    *,
    signal_type: str,
    source: str,
    importance: int,
    confidence: int,
    reason: str,
    payload: dict | None = None,
):

    signal = Signal(
        signal_type=signal_type,
        source=source,
        importance=importance,
        confidence=confidence,
        reason=reason,
        payload=payload or {},
    )

    db.add(signal)
    db.commit()
    db.refresh(signal)


    increment_signal(
        db,
        rule_name=reason,
    )


    signal_data = {
        "signal_type": signal.signal_type,
        "source": signal.source,
        "importance": signal.importance,
        "confidence": signal.confidence,
        "reason": signal.reason,
        "payload": signal.payload,
    }

    alerts = evaluate_signal(signal_data)


    for alert in alerts:
        create_alert(
            db,
            alert_type=alert["alert_type"],
            source=alert["source"],
            priority=alert["priority"],
            status=alert["status"],
            reason=alert["reason"],
            payload=alert["payload"],
        )

        increment_alert(
            db,
            rule_name=reason,
        )



    return signal