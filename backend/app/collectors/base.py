from abc import ABC, abstractmethod


class BaseCollector(ABC):
    """
    Bazowy interfejs dla wszystkich dostawców kursów.
    Każdy collector musi implementować te metody.
    """

    def __init__(
        self,
        provider,
    ):
        self.provider = provider


    @abstractmethod
    def fetch_events(
        self,
    ):
        """
        Pobiera listę wydarzeń sportowych.
        """
        pass


    @abstractmethod
    def fetch_odds(
        self,
        event_id,
    ):
        """
        Pobiera kursy dla konkretnego wydarzenia.
        """
        pass


    def normalize(
        self,
        data,
    ):
        """
        Przygotowanie danych do wspólnego formatu OIP.
        """
        return data