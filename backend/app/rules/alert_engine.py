from typing import Any


def evaluate_signal(
    signal: dict[str, Any],
):
    alerts = []

    importance = signal.get(
        "importance",
        0,
    )

    payload = signal.get(
        "payload",
        {},
    )

    if importance >= 70:

        alerts.append(
            {
                "alert_type": "priority.alert",
                "source": signal.get(
                    "source"
                ),
                "priority": "high",
                "status": "new",
                "reason": signal.get(
                    "reason",
                    "high_importance_signal",
                ),
                "payload": {
                    "signal_type": signal.get(
                        "signal_type"
                    ),
                    "importance": importance,
                    "confidence": signal.get(
                        "confidence"
                    ),
                    "sharp_score": payload.get(
                        "sharp_score"
                    ),
                    "velocity": payload.get(
                        "velocity"
                    ),
                    "bookmaker_weight": payload.get(
                        "bookmaker_weight"
                    ),
                    "movement": payload.get(
                        "movement"
                    ),
                    "market_state": payload.get(
                        "market_state"
                    ),
                },
            }
        )

    return alerts