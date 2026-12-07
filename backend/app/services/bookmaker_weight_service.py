BOOKMAKER_WEIGHTS = {
    "Pinnacle": 100,
    "Betfair": 90,
    "Sportradar": 80,
    "Unibet": 70,
    "Bet365": 70,
}


def get_bookmaker_weight(
    bookmaker_name: str,
):
    return BOOKMAKER_WEIGHTS.get(
        bookmaker_name,
        40,
    )