from rules.base import RuleBase


class RuleEngine:

    def __init__(self):
        self.rules = []

    def register(
        self,
        rule: RuleBase
    ):
        self.rules.append(
            rule
        )

    def evaluate(
        self,
        observation
    ):

        results = []

        for rule in self.rules:

            result = rule.evaluate(
                observation
            )

            if result:
                results.append(
                    result
                )

        return results


engine = RuleEngine()
