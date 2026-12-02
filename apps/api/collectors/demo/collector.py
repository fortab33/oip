from datetime import datetime

from collectors.base import CollectorBase


class DemoCollector(CollectorBase):

    name = "demo"

    def collect(self):

        return {
            "source": self.name,
            "timestamp": datetime.utcnow(),
            "data": {
                "message": "demo event"
            }
        }
