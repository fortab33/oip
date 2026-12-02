from abc import ABC, abstractmethod


class RuleBase(ABC):

    name = "base"

    @abstractmethod
    def evaluate(self, observation):
        pass
