from ..models import OddsHistory


def bookmaker_leader(
    histories: list[OddsHistory],
):
    if not histories:
        return {
            "leader": None,
            "leader_bookmaker_id": None,
            "leader_weight": 0,
            "followers": [],
            "average_lag_minutes": 0.0,
        }

    histories = sorted(
        histories,
        key=lambda h: h.captured_at,
    )

    leader = histories[0]

    followers = []
    total_lag = 0.0

    for history in histories[1:]:

        lag = (
            history.captured_at
            - leader.captured_at
        ).total_seconds() / 60

        total_lag += lag

        followers.append(
            {
                "history_id": history.id,
                "bookmaker_id": history.bookmaker_id,
                "bookmaker_weight": history.bookmaker_weight,
                "lag_minutes": round(
                    lag,
                    2,
                ),
                "sharp_score": history.sharp_score,
            }
        )

    average_lag = 0.0

    if followers:
        average_lag = round(
            total_lag / len(followers),
            2,
        )

    return {
        "leader": leader,
        "leader_history_id": leader.id,
        "leader_bookmaker_id": leader.bookmaker_id,
        "leader_weight": leader.bookmaker_weight,
        "leader_sharp_score": leader.sharp_score,
        "followers": followers,
        "average_lag_minutes": average_lag,
    }