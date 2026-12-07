from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from ..analytics.market_context import MarketContext


class MultiMarketSteamDetector:

    name = "multi_market_steam"


    def detect(
        self,
        db,
        context: "MarketContext",
    ):

        confirmation = (
            context.cross_market_confirmation
        )


        if not confirmation:
            return None


        if (
            confirmation.get("state")
            != "MARKET_CONFIRMATION"
        ):
            return None


        confidence = confirmation.get(
            "confidence",
            0,
        )


        if confidence < 75:
            return None


        markets = confirmation.get(
            "markets",
            [],
        )


        return {
            "signal_type": "MULTI_MARKET_STEAM",

            "source": "cross_market",

            "importance": min(
                100,
                confidence,
            ),

            "confidence": confidence,

            "reason": (
                "multiple_markets_confirm_move"
            ),

            "payload": {
                "markets": markets,
                "cross_market_confidence": confidence,
                "current_market": (
                    context.history.market
                ),
                "selection": (
                    context.history.selection
                ),
            },
        }


detector = MultiMarketSteamDetector()