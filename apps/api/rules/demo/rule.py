from rules.base import RuleBase


class DemoRule(RuleBase):

    name = "demo_rule"

    def evaluate(
        self,
        observation
    ):

        if observation.field == "message":

            return {
                "alert_type": "demo",
                "severity": "low",
                "message": "Demo event detected"
            }

        return None
