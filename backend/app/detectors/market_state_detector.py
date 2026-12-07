from ..services.market_state_service import (
    detect_state_transition,
    get_previous_market_state,
)


class MarketStateDetector:

    name = "MARKET_STATE"

    def detect(
        self,
        db,
        context,
    ):
        history = context.history

        previous = get_previous_market_state(
            db,
            match_id=history.match_id,
            market=history.market,
            selection=history.selection,
        )

        transition = detect_state_transition(
            previous.state if previous else None,
            context.market_state,
        )

        if not transition:
            return None

        if transition in (
            "INITIAL",
            "NO_CHANGE",
        ):
            return None

        if transition.endswith("TO_STEAM"):
            return {
                "signal_type": "STEAM_MOVE",
                "source": "MARKET_STATE",
                "importance": 75,
                "confidence": 80,
                "reason": transition,
                "payload": {
                    "match_id": history.match_id,
                    "market": history.market,
                    "selection": history.selection,
                    "previous_state": (
                        previous.state
                        if previous
                        else None
                    ),
                    "current_state": context.market_state,
                    "transition": transition,
                    "history_id": history.id,
                },
            }

        if transition == "STEAM_TO_REVERSAL":
            return {
                "signal_type": "STEAM_REVERSAL",
                "source": "MARKET_STATE",
                "importance": 90,
                "confidence": 85,
                "reason": transition,
                "payload": {
                    "match_id": history.match_id,
                    "market": history.market,
                    "selection": history.selection,
                    "previous_state": (
                        previous.state
                        if previous
                        else None
                    ),
                    "current_state": context.market_state,
                    "transition": transition,
                    "history_id": history.id,
                },
            }

        return None