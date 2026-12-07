from .base import BaseCollector


class SharpAPICollector(BaseCollector):

    counter = 0


    def fetch_events(
        self,
    ):

        sequences = {

            "1X2_HOME": [
                1.80,
                1.50,
                1.30,
                1.10,
                1.40,
                1.80,
            ],

            "OVER_2.5": [
                1.90,
                1.75,
                1.60,
                1.50,
                1.65,
                1.85,
            ],

            "HANDICAP_HOME_-1": [
                2.10,
                1.95,
                1.80,
                1.70,
                1.85,
                2.00,
            ],
        }


        index = (
            SharpAPICollector.counter
            % 6
        )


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
                "odds": sequences["1X2_HOME"][index],
            },


            {
                "event_id": "test-001",
                "home_team": "Team A",
                "away_team": "Team B",
                "league": "Test League",
                "sport": "football",
                "start_time": "2026-12-06T18:00:00",
                "bookmaker": "Pinnacle",

                "market": "TOTAL",
                "selection": "OVER",
                "line": 2.5,
                "odds": sequences["OVER_2.5"][index],
            },


            {
                "event_id": "test-001",
                "home_team": "Team A",
                "away_team": "Team B",
                "league": "Test League",
                "sport": "football",
                "start_time": "2026-12-06T18:00:00",
                "bookmaker": "Pinnacle",

                "market": "HANDICAP",
                "selection": "HOME",
                "line": -1,
                "odds": sequences["HANDICAP_HOME_-1"][index],
            },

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