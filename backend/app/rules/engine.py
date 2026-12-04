from typing import Any


def evaluate_observation(
    observation: dict[str, Any],
):
    signals = []

    field = observation.get("field")
    value = observation.get("value")

    if field == "odds.home":

        try:
            odds = float(value)

            if odds >= 2.0:

                signals.append(
                    {
                        "event_type": "signal.detected",
                        "source": observation.get("source"),
                        "importance": 70,
                        "confidence": 80,
                        "payload": {
                            "reason": "high_odds",
                            "value": odds,
                        },
                    }
                )

        except ValueError:
            pass

    return signals