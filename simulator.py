import json
import random
import time
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("test.mosquitto.org", 1883, 60)

def generate_payload():
    return {
        "voltage": round(random.uniform(300, 420), 2),
        "current": round(random.uniform(10, 120), 2),
        "temperature": round(random.uniform(25, 75), 2),
        "soc": round(random.uniform(10, 100), 2)
    }

while True:
    payload = generate_payload()
    client.publish("illigo/charger/telemetry", json.dumps(payload))
    print("Published:", payload)
    time.sleep(2)