from abc import ABC, abstractmethod


class JobBase(ABC):

    name = "base"

    @abstractmethod
    def run(self):
        pass
