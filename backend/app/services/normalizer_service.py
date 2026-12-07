from datetime import datetime


def parse_datetime(value):
    if not value:
        return None

    if isinstance(value, datetime):
        return value

    try:
        return datetime.fromisoformat(
            value.replace(
                "Z",
                "+00:00",
            )
        )
    except Exception:
        return None


def normalize_event(
    provider,
    raw_event,
):
    start_time_raw = raw_event.get(
        "start_time",
    )

    return {
        "provider": provider.name,
        "external_id": raw_event.get(
            "event_id",
        ),
        "name": (
            f"{raw_event.get('home_team')} "
            f"vs "
            f"{raw_event.get('away_team')}"
        ),
        "home_team": raw_event.get(
            "home_team",
        ),
        "away_team": raw_event.get(
            "away_team",
        ),
        "sport": raw_event.get(
            "sport",
        ),
        "league": raw_event.get(
            "league",
        ),

        # dla Match
        "start_time": parse_datetime(
            start_time_raw,
        ),

        # dla JSON payload Event
        "start_time_iso": start_time_raw,

        "bookmaker": raw_event.get(
            "bookmaker",
        ),
        "market": raw_event.get(
            "market",
        ),
        "selection": raw_event.get(
            "selection",
        ),
        "odds": raw_event.get(
            "odds",
        ),
        "received_at": datetime.utcnow().isoformat(),
    }


def normalize_odds(
    provider,
    raw_odds,
):
    return {
        "provider": provider.name,
        "event_id": raw_odds.get(
            "event_id",
        ),
        "market": raw_odds.get(
            "market",
        ),
        "selection": raw_odds.get(
            "selection",
        ),
        "odds": raw_odds.get(
            "odds",
        ),
        "received_at": datetime.utcnow().isoformat(),
    }