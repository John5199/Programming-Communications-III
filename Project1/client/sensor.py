from dataclasses import dataclass
from datetime import datetime

@dataclass
class SensorData:
    timestamp: datetime
    type: str
    value: float

    def get_data(self):
        return {
            "timestamp": self.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            "type": self.type,
            "value": self.value
        }