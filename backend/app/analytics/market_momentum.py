from statistics import mean

from ..models import OddsHistory


def get_odds_value(history):
    if history is None:
        return None

    value = history.current_odds

    if value is None:
        return None

    return float(value)


def extract_values(histories: list[OddsHistory]):

    return [
        get_odds_value(h)
        for h in histories
        if get_odds_value(h) is not None
    ]


def calculate_direction(values):

    if len(values) < 2:
        return "FLAT"

    if detect_oscillation(values):
        return "OSCILLATING"

    if values[-1] > values[0]:
        return "UP"

    if values[-1] < values[0]:
        return "DOWN"

    return "FLAT"


def calculate_change(values):

    if len(values) < 2:
        return 0.0

    return round(
        values[-1] - values[0],
        4,
    )


def calculate_change_percent(values):

    if len(values) < 2:
        return 0.0

    start = values[0]

    if start == 0:
        return 0.0

    return round(
        ((values[-1] - start) / start) * 100,
        2,
    )


def calculate_velocity(values):

    if len(values) < 2:
        return 0.0

    changes = []

    for i in range(1, len(values)):
        changes.append(
            abs(values[i] - values[i - 1])
        )

    if not changes:
        return 0.0

    return round(
        mean(changes),
        4,
    )


def detect_oscillation(values):

    if len(values) < 4:
        return False

    directions = []

    for i in range(1, len(values)):

        diff = values[i] - values[i - 1]

        if diff > 0:
            directions.append("UP")

        elif diff < 0:
            directions.append("DOWN")


    if len(directions) < 3:
        return False


    changes = 0

    for i in range(1, len(directions)):

        if directions[i] != directions[i - 1]:
            changes += 1


    return changes >= 2


def detect_reversal(values):

    if len(values) < 4:
        return False


    first = values[-4]
    second = values[-3]
    third = values[-2]
    fourth = values[-1]


    first_move = second - first
    second_move = fourth - third


    if first_move == 0:
        return False


    return (
        first_move > 0 and second_move < 0
    ) or (
        first_move < 0 and second_move > 0
    )


def calculate_momentum_score(
    change_percent,
    velocity,
    oscillation,
    reversal,
):

    score = abs(change_percent) * 3


    if velocity >= 0.30:
        score += 30

    elif velocity >= 0.15:
        score += 15


    if oscillation:
        score += 20


    if reversal:
        score += 25


    return min(
        int(score),
        100,
    )


def classify_state(
    score,
    oscillation,
    reversal,
):

    if reversal:
        return "REVERSAL"

    if score >= 80:
        return "STEAM"

    if oscillation and score >= 40:
        return "VOLATILE"

    if score >= 50:
        return "ACTIVE"

    if score >= 20:
        return "MOVING"

    return "NORMAL"


def calculate_strength(score):

    if score >= 90:
        return "VERY_STRONG"

    if score >= 70:
        return "STRONG"

    if score >= 40:
        return "MEDIUM"

    if score >= 20:
        return "WEAK"

    return "NONE"


def momentum(
    histories: list[OddsHistory],
):

    values = extract_values(histories)


    direction = calculate_direction(
        values
    )

    change = calculate_change(
        values
    )

    change_percent = calculate_change_percent(
        values
    )

    velocity = calculate_velocity(
        values
    )

    oscillation = detect_oscillation(
        values
    )

    reversal = detect_reversal(
        values
    )


    score = calculate_momentum_score(
        change_percent,
        velocity,
        oscillation,
        reversal,
    )


    state = classify_state(
        score,
        oscillation,
        reversal,
    )


    return {

        "direction": direction,

        "change": change,

        "change_percent": change_percent,

        "velocity": velocity,

        "oscillation": oscillation,

        "reversal": reversal,

        "momentum_score": score,

        "strength": calculate_strength(
            score
        ),

        "state": state,
    }