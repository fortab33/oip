from .book_lag_detector import BookLagDetector
from .market_state_detector import MarketStateDetector
from .odds_drop_detector import OddsDropDetector
from .odds_rise_detector import OddsRiseDetector
from .steam_move_detector import SteamMoveDetector
from .multi_market_steam_detector import MultiMarketSteamDetector


DETECTORS = [
    MarketStateDetector(),
    OddsDropDetector(),
    OddsRiseDetector(),
    SteamMoveDetector(),
    BookLagDetector(),
    MultiMarketSteamDetector(),
]