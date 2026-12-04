from sqlalchemy.orm import Session

from ..rules.engine import evaluate_observation
from .signal_service import create_signal



from ..models import Observation

def evaluate_and_create_signals(
    db: Session,
    observation: Observation,
):

    data = {
        "source": observation.source,
        "field": observation.field,
        "value": observation.value,
    }


    signals = evaluate_observation(data)


    created = []

    for signal in signals:

        created_signal = create_signal(
            db,
            signal_type=signal["event_type"],
            source=signal["source"],
            importance=signal["importance"],
            confidence=signal["confidence"],
            reason=signal["payload"].get(
                "reason",
                "rule_match"
            ),
            payload=signal["payload"],
        )

        created.append(created_signal)


    return created