from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from ..analytics.market_context import MarketContext


class BookLagDetector:

    name = "BOOK_LAG"

    def detect(
        self,
        db,
        context: "MarketContext",
    ):
        history = context.history

        leader = context.bookmaker_leader

        leader_bookmaker_id = leader.get(
            "leader_bookmaker_id"
        )

        followers = leader.get(
            "followers",
            [],
        )

        if not leader_bookmaker_id:
            return None

        if not followers:
            return None

        delayed_books = [
            book
            for book in followers
            if book.get(
                "lag_minutes",
                0,
            ) > 0
        ]

        if not delayed_books:
            return None

        highest_lag = max(
            delayed_books,
            key=lambda x: x.get(
                "lag_minutes",
                0,
            ),
        )

        payload = {
            "history_id": history.id,
            "match_id": history.match_id,
            "market": history.market,
            "selection": history.selection,
            "leader_bookmaker_id": leader_bookmaker_id,
            "leader_weight": leader.get(
                "leader_weight",
            ),
            "leader_sharp_score": leader.get(
                "leader_sharp_score",
            ),
            "delayed_bookmakers": delayed_books,
            "highest_lag": highest_lag,
            "market_state": context.market_state,
        }

        return {
            "signal_type": "BOOK_LAG",
            "source": "BookLagDetector",
            "importance": 70,
            "confidence": 80,
            "reason": "bookmaker_delay_detected",
            "payload": payload,
        }