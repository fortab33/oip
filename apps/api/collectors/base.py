from abc import ABC, abstractmethod


class CollectorBase(ABC):

    name = "base"

    @abstractmethod
    def collect(self):
        pass
