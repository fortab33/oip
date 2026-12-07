from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..analytics.market_context import MarketContext


class SteamMoveDetector:

    name = "STEAM_MOVE"

    def detect(
        self,
        db,
        context: "MarketContext",
    ):
        history = context.history

        momentum = context.momentum
        consensus = context.consensus
        leader = context.bookmaker_leader

        momentum_score = momentum.get(
            "momentum_score",
            0,
        )

        consensus_percent = consensus.get(
            "consensus_percent",
            0,
        )

        leader_weight = leader.get(
            "leader_weight",
            0,
        )

        if momentum_score < 75:
            return None

        print(
            "[STEAM_DEBUG]",
            momentum_score,
            consensus_percent,
            leader_weight,
        )
      
        if consensus_percent < 50:
            return None

        if leader_weight < 50:
            return None

        payload = {
            "history_id": history.id,
            "match_id": history.match_id,
            "bookmaker_id": history.bookmaker_id,
            "market": history.market,
            "selection": history.selection,
            "previous_odds": history.previous_odds,
            "current_odds": history.current_odds,
            "delta": history.delta,
            "delta_percent": history.delta_percent,
            "momentum": momentum,
            "consensus": consensus,
            "bookmaker_leader": {
                "leader_bookmaker_id": leader.get(
                    "leader_bookmaker_id"
                ),
                "leader_weight": leader.get(
                    "leader_weight"
                ),
                "leader_sharp_score": leader.get(
                    "leader_sharp_score"
                ),
            },
            "market_state": context.market_state,
        }

        return {
            "signal_type": "STEAM_MOVE",
            "source": "SteamMoveDetector",
            "importance": 85,
            "confidence": 85,
            "reason": "strong_market_movement",
            "payload": payload,
        }