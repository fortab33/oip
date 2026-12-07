from .base import BaseCollector


class SharpAPICollector(BaseCollector):

    counter = 0

    def fetch_events(
        self,
    ):
        sequence = [
            1.80,
            1.50,
            1.30,
            1.10,
            1.40,
            1.80,
        ]

        odds = sequence[
            SharpAPICollector.counter
            % len(sequence)
        ]

        SharpAPICollector.counter += 1

        return [
            {
                "event_id": "test-001",
                "home_team": "Team A",
                "away_team": "Team B",
                "league": "Test League",
                "sport": "football",
                "start_time": "2026-12-06T18:00:00",
                "bookmaker": "Pinnacle",
                "market": "1X2",
                "selection": "HOME",
                "odds": odds,
            }
        ]


    def fetch_odds(
        self,
        event_id,
    ):
        return []


    def normalize(
        self,
        data,
    ):
        return data