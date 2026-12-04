from typing import Any


def evaluate_signal(
    signal: dict[str, Any],
):
    alerts = []

    importance = signal.get(
        "importance",
        0
    )

    if importance >= 70:

        alerts.append(
            {
                "alert_type": "priority.alert",
                "source": signal.get("source"),
                "priority": "high",
                "status": "new",
                "reason": signal.get(
                    "reason",
                    "high_importance_signal"
                ),
                "payload": {
                    "signal_type": signal.get(
                        "signal_type"
                    ),
                    "importance": importance,
                    "confidence": signal.get(
                        "confidence"
                    ),
                },
            }
        )

    return alerts