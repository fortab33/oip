from ..models import OddsHistory
from ..analytics.market_context import build_market_context


def process_odds_history(
    db,
    history: OddsHistory,
):

    try:

        context = build_market_context(
            db,
            history,
        )


        return context


    except Exception as e:

        print(
            "[DETECTOR_ERROR]",
            e,
        )

        return None