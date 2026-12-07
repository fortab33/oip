from ..models import OddsHistory


def consensus(
    histories: list[OddsHistory],
):
    down = 0
    up = 0
    stable = 0

    bookmakers = set()

    for history in histories:

        bookmakers.add(
            history.bookmaker_id,
        )

        if history.movement == "ODDS_DROP":
            down += 1

        elif history.movement == "ODDS_UP":
            up += 1

        else:
            stable += 1

    total = down + up + stable

    if total == 0:
        return {
            "bookmakers": 0,
            "down": 0,
            "up": 0,
            "stable": 0,
            "consensus_direction": "UNKNOWN",
            "consensus_percent": 0.0,
            "is_consensus": False,
        }

    direction = "STABLE"
    dominant = stable

    if down > dominant:
        dominant = down
        direction = "DOWN"

    if up > dominant:
        dominant = up
        direction = "UP"

    percent = round(
        (dominant / total) * 100,
        2,
    )

    return {
        "bookmakers": len(bookmakers),
        "down": down,
        "up": up,
        "stable": stable,
        "consensus_direction": direction,
        "consensus_percent": percent,
        "is_consensus": percent >= 70,
    }