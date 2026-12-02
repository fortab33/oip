from collectors.base import CollectorBase


class CollectorRegistry:

    def __init__(self):
        self.collectors = []

    def register(
        self,
        collector: CollectorBase
    ):
        self.collectors.append(
            collector
        )

    def get_all(self):
        return self.collectors


registry = CollectorRegistry()
