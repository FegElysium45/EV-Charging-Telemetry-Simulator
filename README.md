# EV Charging Telemetry Simulator

A simple Python script that simulates telemetry from an EV charging station.  
It generates voltage, current, temperature, and battery SOC and publishes them via MQTT.  
Useful for testing IoT backends, dashboards, and early-stage charger integrations.

### Features
- Simulated charger telemetry
- MQTT publishing
- Configurable interval
- JSON payload

### Tech Stack
- Python 3
- paho-mqtt
- random, json

### How to Run
pip install -r requirements.txt
python simulator.py