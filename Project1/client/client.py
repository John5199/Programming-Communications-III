from config import SENSORS, SEND_INTERVAL, HOST, PORT
from simulator import SensorSimulator
import socket
import json
import time

sensors = [SensorSimulator(sensor_type) for sensor_type in SENSORS]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    while True:
        payload = [sensor.generate().get_data() for sensor in sensors]
        s.sendall(json.dumps(payload).encode())
        time.sleep(SEND_INTERVAL)