from sqlalchemy.orm import Session

from ..models import OddsHistory, Signal

from ..detectors.registry import DETECTORS



def save_signal(
    db: Session,
    signal_data: dict,
):
    signal = Signal(
        signal_type=signal_data.get(
            "signal_type",
            "UNKNOWN",
        ),
        source=signal_data.get(
            "source",
            "UNKNOWN",
        ),
        importance=signal_data.get(
            "importance",
            0,
        ),
        confidence=signal_data.get(
            "confidence",
            0,
        ),
        reason=signal_data.get(
            "reason",
            "unknown",
        ),
        payload=signal_data.get(
            "payload",
            {},
        ),
    )


    db.add(signal)
    db.commit()
    db.refresh(signal)


    print(
        "[SIGNAL_STORE]",
        signal.id,
        signal.signal_type,
        signal.importance,
        signal.confidence,
    )


    return signal



def calculate_signal_score(
    signal_data: dict,
    history: OddsHistory,
):
    score = 0


    score += signal_data.get(
        "importance",
        0,
    )


    confidence = signal_data.get(
        "confidence",
        0,
    )

    score += confidence * 0.2


    if history.sharp_score:
        score += (
            history.sharp_score * 0.25
        )


    if history.bookmaker_weight:
        score += (
            history.bookmaker_weight * 0.1
        )


    if score > 100:
        score = 100


    return round(
        score,
        2,
    )



def process_market_event(
    db: Session,
    history: OddsHistory,
    context,
):

    signals = []


    print(
        "[DETECTOR_ENGINE_START]",
        history.id,
        history.market,
        history.selection,
    )


    for detector in DETECTORS:

        try:

            result = detector.detect(
                db,
                context,
            )


            if result is None:
                continue


            print(
                "[DETECTOR]",
                detector.name,
                result.get(
                    "signal_type"
                ),
            )


            score = calculate_signal_score(
                result,
                history,
            )


            result["payload"]["sharp_score"] = score


            saved = save_signal(
                db,
                result,
            )


            signals.append(
                saved
            )


        except Exception as e:

            print(
                "[DETECTOR_ERROR]",
                detector.name,
                e,
            )


    print(
        "[DETECTOR_ENGINE_END]",
        "signals=",
        len(signals),
    )


    return signals