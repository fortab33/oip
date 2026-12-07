from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from ..analytics.market_context import MarketContext


class OddsDropDetector:

    name = "ODDS_DROP"

    def detect(
        self,
        db,
        context: "MarketContext",
    ):
        history = context.history

        if history.movement != "ODDS_DROP":
            return None

        momentum = context.momentum
        consensus = context.consensus
        leader = context.bookmaker_leader

        importance = 50
        confidence = 70

        if momentum.get("momentum_score", 0) >= 70:
            importance += 20
            confidence += 10

        if consensus.get("is_consensus"):
            importance += 15
            confidence += 10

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
            "leader": {
                "bookmaker_id": leader.get(
                    "leader_bookmaker_id"
                ),
                "weight": leader.get(
                    "leader_weight"
                ),
            },
            "market_state": context.market_state,
        }

        return {
            "signal_type": "ODDS_DROP",
            "source": "OddsDropDetector",
            "importance": min(
                importance,
                100,
            ),
            "confidence": min(
                confidence,
                100,
            ),
            "reason": "odds_drop_detected",
            "payload": payload,
        }