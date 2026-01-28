import random
from datetime import datetime
from sensor import SensorData

class SensorSimulator:
    def __init__(self, sensor_type):
        self.sensor_type = sensor_type

    def generate(self):
        return SensorData(
            timestamp=datetime.now(),
            type=self.sensor_type,
            value=round(random.uniform(0, 100), 2)
        )