from datetime import datetime


class DemoCollector:

    name = "demo"

    def collect(self):
        return {
            "source": self.name,
            "timestamp": datetime.utcnow(),
            "data": {
                "message": "demo event"
            }
        }